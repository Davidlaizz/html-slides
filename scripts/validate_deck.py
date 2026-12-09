#!/usr/bin/env python3
"""Zero-dependency validator for self-contained 16:9 HTML slide decks."""

import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

UNICODE_SUB_SUP = set("₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜ⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ")


def validate_deck(html_path: str) -> int:
    if not os.path.isfile(html_path):
        print(f"ERROR: File not found: {html_path}")
        return 1

    base_dir = os.path.dirname(os.path.abspath(html_path))
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Strip HTML comments before structural checks
    clean_html = re.sub(r"<!--.*?-->", "", html, flags=re.S)

    # 1. Slides (attribute-order agnostic)
    slide_tags = re.findall(r'<section\b[^>]*\bclass=["\'][^"\']*\bslide\b[^"\']*["\'][^>]*>', clean_html)
    missing_titles = [
        i + 1 for i, tag in enumerate(slide_tags) if not re.search(r'\bdata-title=["\'][^"\']+["\']', tag)
    ]

    # 2. Inline SVGs: XML, Unicode sub/sup, viewBox, anim-step misuse, dangling refs, tspan dy, tiny fonts
    svgs = re.findall(r"<svg\b.*?</svg>", clean_html, flags=re.S)
    xml_errors = []
    svg_sub_hits = []
    missing_viewbox = []
    svg_anim_step = []
    dangling_svg_refs = []
    unclosed_tspan_dy = []
    tiny_svg_fonts = []

    all_doc_ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', clean_html))

    for idx, svg in enumerate(svgs, start=1):
        # XML well-formedness (tolerate HTML5 &nbsp; / unnamespaced xlink:href)
        xml_test = svg.replace("&nbsp;", "&#160;")
        if "xlink:href" in xml_test and "xmlns:xlink" not in xml_test:
            xml_test = xml_test.replace("<svg", '<svg xmlns:xlink="http://www.w3.org/1999/xlink"', 1)
        try:
            ET.fromstring(xml_test)
        except ET.ParseError as exc:
            xml_errors.append((idx, str(exc)))

        if not re.search(r'\bviewBox=["\'][^"\']+["\']', svg):
            missing_viewbox.append(idx)

        found_sub = sorted({ch for ch in svg if ch in UNICODE_SUB_SUP})
        if found_sub:
            svg_sub_hits.append((idx, "".join(found_sub)))

        if re.search(r'\bclass=["\'][^"\']*\banim-step\b', svg):
            svg_anim_step.append(idx)

        # Dangling url(#...) references inside SVG
        for ref in re.findall(r'url\(#([^)]+)\)', svg):
            if ref not in all_doc_ids:
                dangling_svg_refs.append((idx, ref))

        # Check positive <tspan dy="..."> without a negative reset when followed by more text
        for text_blk in re.findall(r"<text\b[^>]*>.*?</text>", svg, flags=re.S):
            dys = [float(v) for v in re.findall(r'<tspan\b[^>]*\bdy=["\']([+-]?\d+(?:\.\d+)?)["\']', text_blk)]
            if dys and sum(dys) > 1.5 and re.search(r'</tspan>\s*[^<\s]', text_blk):
                unclosed_tspan_dy.append(idx)
                break

        # Tiny SVG font-size warning (< 11px)
        for fs in re.findall(r'font-size=["\']?(\d+(?:\.\d+)?)', svg):
            if float(fs) < 11.0:
                tiny_svg_fonts.append((idx, fs))
                break

    # 3. Duplicate IDs across document
    ids = re.findall(r'\bid=["\']([^"\']+)["\']', clean_html)
    dup_ids = [k for k, v in Counter(ids).items() if v > 1]

    # 4. Local asset resolution (<img> and SVG <image>)
    asset_srcs = re.findall(r'<(?:img|image)\b[^>]*(?:src|href)=["\']([^"\']+)["\']', clean_html)
    missing_assets = []
    for src in asset_srcs:
        if src.startswith(("http://", "https://", "data:", "#")):
            continue
        full = os.path.normpath(os.path.join(base_dir, src))
        if not os.path.isfile(full):
            missing_assets.append(src)

    # 5. External CDN resource loads (exclude benign <a href="https://..."> citations)
    ext_resources = []
    ext_resources += re.findall(r'<(?:script|img|source|iframe)\b[^>]*\bsrc=["\'](https?://[^"\']+)["\']', clean_html)
    ext_resources += re.findall(r'<link\b[^>]*\bhref=["\'](https?://[^"\']+)["\']', clean_html)
    ext_resources += re.findall(r'@import\s+(?:url\()?["\']?(https?://[^"\')\s]+)', clean_html)
    ext_resources += re.findall(r'url\(["\']?(https?://[^"\')\s]+)["\']?\)', clean_html)

    # 6. Badge denominator consistency check (e.g. "03 / 12" in a 13-slide deck)
    badge_mismatches = []
    for m in re.finditer(r'class=["\']slide-badge["\'][^>]*>\s*(\d+)\s*/\s*(\d+)\s*<', clean_html):
        denom = int(m.group(2))
        if denom != len(slide_tags):
            badge_mismatches.append(f"{m.group(1)}/{denom} (expected /{len(slide_tags)})")

    print(f"Deck: {html_path}")
    print(f"  Slides: {len(slide_tags)}")
    print(f"  Inline SVGs: {len(svgs)}")
    print(f"  XML errors: {xml_errors}")
    print(f"  Duplicate IDs: {dup_ids}")
    print(f"  Dangling SVG refs: {dangling_svg_refs}")
    print(f"  SVG Unicode sub/sup: {svg_sub_hits}")
    print(f"  SVG .anim-step misuse: {svg_anim_step}")
    print(f"  SVG missing viewBox: {missing_viewbox}")
    print(f"  Missing local assets: {missing_assets}")
    print(f"  External CDN resources: {ext_resources}")
    if missing_titles or badge_mismatches or unclosed_tspan_dy or tiny_svg_fonts:
        print("  Warnings:")
        if missing_titles:
            print(f"    - Slides missing data-title: {missing_titles}")
        if badge_mismatches:
            print(f"    - Slide badge denominator mismatch: {badge_mismatches}")
        if unclosed_tspan_dy:
            print(f"    - Possible unclosed <tspan dy> in SVG(s): {unclosed_tspan_dy}")
        if tiny_svg_fonts:
            print(f"    - SVG font-size < 11px detected: {tiny_svg_fonts}")

    failed = bool(
        len(slide_tags) == 0
        or xml_errors
        or dup_ids
        or dangling_svg_refs
        or svg_sub_hits
        or svg_anim_step
        or missing_viewbox
        or missing_assets
        or ext_resources
    )
    print("RESULT:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_deck.py <path-to-deck.html>")
        sys.exit(2)
    sys.exit(validate_deck(sys.argv[1]))
