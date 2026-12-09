# Diagram Design Guide for HTML Slides

This reference integrates the editorial schematic craft of **[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)** into offline 16:9 HTML presentations.

---

## 1. Using Local `diagram-design` When Installed

If the full `diagram-design` skill is installed on the machine, check these standard paths in order (replace `~` with `$HOME` on macOS/Linux or `%USERPROFILE%` on Windows):
1. `~/.agents/skills/diagram-design/`
2. `~/.gemini/antigravity/skills/diagram-design/`
3. `~/.codex/skills/diagram-design/`

When building a specialized topology (e.g. architecture delta, sequence, state machine, Sankey, radar, Wardley map, layer stack), read its matching `references/type-<name>.md` before drawing, and optionally run its `scripts/verify_geometry.py` on standalone SVG checks.

If `diagram-design` is not installed, follow the self-contained rules in Sections 2–5 below.

---

## 2. Adapting `diagram-design` to 16:9 Offline Slides

Standalone `diagram-design` defaults assume scrollable web pages and Google Fonts. When embedding inside `html-slides`, apply these four adaptations:

| Aspect | Standalone `diagram-design` | Inside `html-slides` (16:9 Offline) |
| :--- | :--- | :--- |
| **Style guide gate** | Asks user to customize `#f5f5f5` / `#bf4520` | **Skip the gate** — inherit `html-slides` semantic tokens directly (`#ffffff`/`#f8fafc` paper, `#0f172a` ink, `#64748b` muted, `--c-blue/--c-violet/--c-teal/--c-amber/--c-rose` accents). |
| **Fonts** | Google Fonts (`Instrument Serif`, `Geist`, `Geist Mono`) | **Zero CDN** — use `--font-sans` for node names, `--font-mono` only for technical identifiers/badges, and `.svg-math` (Georgia italic + `<tspan>` subscripts) for math symbols. |
| **Sizing** | `min-width = viewBox width` + `overflow-x: auto` | Fit cleanly inside `.diagram-frame` with `viewBox="0 0 W H"` and `width: 100%; height: 100%` so the diagram scales with the `1280×720` stage without scrollbars. |
| **IDs & Motion** | Generic marker IDs (`#arrow`) | Prefix all `<defs>` IDs per slide (e.g. `s4-arr-blue`) so `G`-view thumbnail clones never collide. Animate SVG groups via opacity-only `.anim-svg` (never CSS `transform` on `<g transform>`). |

---

## 3. High-Frequency Visual Types for Presentations

Before drawing, ask: *Would a clean table or 2-sentence callout teach this faster?* If yes, skip the diagram. Otherwise pick the dominant visual type:

| What the slide explains | Visual Type | `diagram-design` Reference |
| :--- | :--- | :--- |
| System components, modules & signal flow | **Architecture** | `references/type-architecture.md` |
| How a variant modifies a baseline architecture (Before → After) | **Architecture delta** | `references/type-architecture-delta.md` |
| Multi-stage pipeline or training/inference workflow | **Process / Data flow** | `references/type-process.md`, `type-data-flow.md` |
| Feedback cycle, recurrent state update, RL / control loop | **Loop / Flywheel** | `references/type-loop.md` |
| 2×2 taxonomy or paradigm positioning | **Quadrant** | `references/type-quadrant.md` |
| Abstraction hierarchy or protocol stack | **Layer stack** | `references/type-layers.md` |
| Time-ordered interactions across agents/services | **Sequence** | `references/type-sequence.md` |
| Modes, guards & lifecycle transitions | **State machine** | `references/type-state.md` |
| Branching decision logic | **Flowchart** | `references/type-flowchart.md` |
| Hierarchical decomposition | **Tree / Nested** | `references/type-tree.md`, `type-nested.md` |
| Milestones or research evolution | **Timeline** | `references/type-timeline.md` |
| Quantitative benchmarks & multi-axis trade-offs | **Bar / Line / Radar / Scatter** | `type-bar.md`, `type-line.md`, `type-radar.md`, `type-scatter.md` |

---

## 4. Philosophy & Complexity Budget

> *"The schematic isn't done when everything is added. It's done when nothing can be removed."*

- **Target density**: ~4/10 — technically complete, immediately readable from the back of a meeting room.
- **Per-diagram budget**:
  - **≤ 9 nodes** (if two concepts always travel together, merge them; if > 9, split into Overview + Detail slides).
  - **≤ 12 arrows** (if alignment already implies order, delete the arrow).
  - **1–2 focal accents** per diagram (putting accent color on 5 boxes erases the focal point).
  - **4px spatial grid**: align node origins, widths, heights, and gaps cleanly on multiples of 4px.

---

## 5. Non-Negotiable Connector & Styling Rules

1. **Arrows behind boxes**: Emit connector `<path>` / `<line>` elements *before* node `<g>` elements in SVG order.
2. **Orthogonal only**: Use straight axis-aligned lines when sharing `x` or `y`, and rounded right-angle elbows (`r = 6–8`) for off-axis routes. Avoid messy diagonal slants.
3. **Masked labels with breathing room**: Place arrow labels on an opaque background `<rect>` matching the frame fill (`#f8fafc` or `#ffffff`) with 6–10px clearance from the stroke. Never use vertical `writing-mode` text.
4. **No overlapping or stacked strokes**: Offset parallel paths by ≥ 12px; never share attach points on a box edge — fan them evenly at `L * k / (N + 1)` (≥ 12px apart).
5. **No transit behind unrelated boxes**: Reroute around intervening nodes. Only if geometrically unavoidable, use a dashed stroke (`4,3`) and keep labels outside the obstruction.
6. **Borders over shadows**: Use crisp `1–1.5px` hairline borders and `rx="6"`–`10"` radii; avoid heavy drop shadows, neon dark-mode glow, or identical cookie-cutter boxes that erase visual hierarchy.
7. **Crisp math subscripts & readable font floors**:
   - Never put Unicode subscripts/superscripts (`ₜ`, `₊`, `₁`, `²`) in SVG `<text>`. Use `.svg-math` + `<tspan dy="3.5" font-size="74%">...</tspan><tspan dy="-3.5"></tspan>`.
   - **Minimum readable font-size floors** (for `viewBox` width ~900–1100 rendered inside `1280×720`): primary node titles & math symbols **≥ 18–22px**, secondary labels & arrow annotations **≥ 14–15px**, absolute floor **≥ 12px** (never `< 11px`). HTML card body text **≥ 13.5–14px**.
