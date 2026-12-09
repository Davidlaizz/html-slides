---
name: html-slides
description: Build polished, self-contained, offline-ready 16:9 browser HTML presentations combining editorial inline SVG architecture diagrams (diagram-design craft), well-framed real images/figures/screenshots, PowerPoint-style step reveals, a live 16:9 visual thumbnail overview (G), hideable dock (H), PDF export, and an optional natural human-tone spoken script. Use whenever the user asks for an HTML presentation, interactive browser slide deck, group meeting slides (组会汇报/组会PPT), technical talk or paper reading slides, or says "做个HTML汇报" / "做成PPT" (unless they specifically require an editable `.pptx` binary file).
---

# HTML Slides

Create clean, editorial, zero-CDN 16:9 HTML presentations that run offline in any browser, blend crisp vector schematics with real visual evidence, feel like PowerPoint during live delivery, and export cleanly to PDF.

## Bundled Resources

- **[assets/deck-shell-template.html](assets/deck-shell-template.html)** — Ready-to-copy CSS design system + JS runtime (16:9 auto-scaling stage, semantic palette, `.pill*`/`.accent-*`/`.cover-*`/`.comp-table` utilities, step-by-step reveal engine, `G` visual thumbnail overview with SVG ID isolation, `H` hideable dock with restore toast, `↑/↓` whole-slide jump, `←/→/Space` step advance, `@media print` PDF export). **Copy this file to the target path first**, then insert slides and `setupChoreography()` calls — avoids re-emitting 500+ lines of boilerplate CSS/JS.
- **[references/diagram-design-guide.md](references/diagram-design-guide.md)** — Editorial SVG schematic playbook integrating [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) (visual-type picker, 16:9 offline adaptations, complexity budget, font-size floors, and connector rules). Read before designing architecture diagrams or complex schematics.
- **[scripts/validate_deck.py](scripts/validate_deck.py)** — Zero-dependency Python validator checking slide count, SVG XML validity, duplicate/dangling IDs, Unicode sub/sup leaks, `.anim-step` SVG misuse, missing local assets, external CDN loads, and badge/font warnings.

---

## Workflow (Iterative by Default)

Real presentations evolve through feedback. Prefer **Fast V1 → Lock Content & Visuals → Layer Animations → Spoken Script** when iterating with the user, rather than over-investing upfront before structure is confirmed:

1. **Plan Story & Space Budget**
   - Confirm audience, duration, presenter/date/institution (when relevant), and storyline (e.g., Cover → Framing → Master Architecture → Sub-routes/Modules → Visual Cases → Summary Table → Reflections & Q&A).
   - Keep **one clear idea per slide**. Usable body area inside `1280×720` (after padding and ~80px header) is roughly **`1188 × 560px`** — design for zero scrolling or clipping.
   - Localize `<html lang>`, dock buttons, and overview labels to match the deck's language (default template is `zh-CN`; switch to English labels for English talks).

2. **Copy the Shell & Author Slides**
   - Copy `<skill-dir>/assets/deck-shell-template.html` to the target HTML path, then add `<section class="slide" data-id="..." data-title="...">` elements inside `#deckScaler` (refer to the commented sample slides in the template for exact DOM nesting).
   - Footer progress widths auto-compute in JS — just include `<div class="slide-footer-bar"><div class="slide-footer-progress"></div></div>`.

3. **Handle User-Uploaded Visuals by Intent**
   Identify which of 4 roles an uploaded image serves:
   - **Reference architecture/diagram** → Redraw faithfully as crisp inline SVG preserving exact topology and user terminology.
   - **Empirical result / screenshot / paper figure** → Crop out extraneous chrome (optionally with Python `PIL`/`Pillow` if installed), save under `assets/`, and embed directly.
   - **Cover / brand reference** → Mirror layout proportions and crop any logo cleanly into `assets/logo.png`.
   - **Annotated review screenshot (e.g. red boxes)** → Apply surgical fixes strictly to the boxed areas.

4. **Choreograph Step-by-Step Reveals (`setupChoreography`)**
   - Bind steps using semantic **`byId('slide-id')`** selectors (never fragile numeric `slides[idx]` indices that drift when slides are inserted or deleted).
   - Call `tagStep(el, stepNumber, delayMs, isSvg)`: `isSvg = false` for HTML (`.anim-step`), `isSvg = true` for SVG `<g transform>` groups (opacity-only `.anim-svg`).
   - Keep **0–4 steps per slide**. Leave the closing reflections/Q&A panel immediately visible unless step-hiding is requested.

5. **Validate Automatically**
   - Run the validator using the skill directory path:
     ```bash
     python3 <skill-dir>/scripts/validate_deck.py <path-to-deck.html>
     # On Windows PowerShell: python <skill-dir>\scripts\validate_deck.py <path-to-deck.html>
     ```
   - Require `RESULT: PASS` and review any warnings (missing `data-title`, badge denominator mismatch, tiny SVG fonts `< 11px`, unclosed `<tspan dy>`). If Playwright or a headless browser is available, optionally spot-check dense slides for visual overflow.

6. **Sync Companion Spoken Script (When Requested or Helpful)**
   - Save `<name>_script.md` synced 1-to-1 with every slide and `[点击]` beat (~210–230 Chinese chars/min or ~130–150 English words/min, including pauses for pointing at visuals).
   - Whenever slides are added, removed, or reordered, audit `setupChoreography()` bindings and re-sync script slide numbers & `[点击]` cues.

---

## Visual, Copy & Revision Craft

### Slide Archetypes
- **Minimalist Cover**: Optional top-right logo, bold accent title, crisp subtitle, presenter & date. No `.eyebrow`, no clutter.
- **Framing / Taxonomy**: Header + `.diagram-frame` + `.grid-3` `.card-white` cards.
- **Master Architecture Anchor**: Full-width `.diagram-frame` SVG + compact bottom symbol legend for later cross-referencing.
- **Mechanism vs. Structural Diff**: `.dual-diagram` (left intuition; right annotated mutation of master architecture) + bottom takeaway cards.
- **Visual Case Study**: `.dual-diagram` with side-by-side real images/screenshots. Let visuals breathe — keep on-slide text to concise labels and put deep critique in the spoken script.
- **Comparison Matrix**: `.comp-table` with semantic color columns + `.callout-bar`.
- **Closing Synthesis + Dark Reflections Panel**: Left visual recap + right dark panel (`#0f172a`, 3 concise reflection cards, `Thank You · Q & A`).

### Editorial SVG & Image Rules
- Read [references/diagram-design-guide.md](references/diagram-design-guide.md) before drawing complex schematics (≤ 9 nodes, ≤ 12 arrows, 1–2 focal accents, arrows behind boxes, orthogonal elbows, masked labels, `.svg-math` + `<tspan>` subscripts, per-slide `<defs>` ID prefixes).
- **Readable font floors**: For `viewBox` width ~900–1100, keep primary node/math labels **≥ 18–22px**, secondary/edge labels **≥ 14–15px** (never `< 12px`), and HTML card text **≥ 13.5–14px**.
- **Images**: Store locally in `assets/` with relative paths; use `object-fit: cover` for scenes/renders and `object-fit: contain` for paper charts/plots so labels never clip.

### Terminology, Anti-AI Copy & Surgical Revision Discipline
- **Respect exact terminology**: Use the user's or source paper's exact terms verbatim (don't inflate `Pred` into jargon like `动力学预测`), and unify canonical terms across all SVGs, cards, and script.
- **Zero AI flavor on BOTH slides and spoken script**: Use plain, concrete phrasing; avoid em-dash (`——`) stacking and nested clauses; ban clichés (`赋能`, `抓手`, `拉通`, `体感`, `深层局限`, `核心分歧`, `一页带走`, `横向收敛`, `核心底座`, `一目了然`, `老生常谈`, `总结来看`, `总结升华`, `天花板`, `押注`, `不止…更…`). On spoken scripts, talk *around* visuals naturally instead of chanting bullet lists.
- **Surgical editing**: When the user asks to remove or tweak specific elements (e.g. via screenshots), scope edits strictly to those slides/elements — never globally strip eyebrows/captions or alter untouched panels. When the user asks a conceptual question ("为什么…", "这里合理吗"), answer first without modifying files.

---

## Interactive Controls (Built into the Shell)

| Input | Action |
| :--- | :--- |
| `→` / `Space` / `PageDown` / Click canvas | Advance next step (or next slide) |
| `←` / `PageUp` | Previous step (or previous slide) |
| `↑` / `↓` (or `Shift + ←/→`) | Jump directly to previous / next whole slide |
| `A` | Reveal all steps on current slide |
| `M` | Toggle step-by-step animation mode |
| `G` | Open / close PowerPoint-style **16:9 visual thumbnail overview** |
| `F` | Toggle fullscreen mode |
| `H` (or `隐藏 [H]` / corner restore button) | Hide / show floating dock & expand slide scale |
| `Home` / `End` / `Esc` | First slide / last slide / close overview |
| `导出 PDF` / `Ctrl+P` | Exact 1280×720 full-reveal PDF print layout |
