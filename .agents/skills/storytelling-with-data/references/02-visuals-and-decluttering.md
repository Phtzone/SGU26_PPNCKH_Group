# Choosing an Effective Visual & Eliminating Clutter (Chapters 2 & 3)

## Chapter 2 — Choosing an Effective Visual

Twelve visual types cover the vast majority of business and scientific communication needs:

| Visual Type | Best Used For | Key Design Rules |
|---|---|---|
| **Simple Text** | Sharing **1–2 headline numbers** | Make the number huge and bold; pair with a few concise supporting words. Don't force a chart for 1–2 numbers. |
| **Table** | Mixed units, exact lookups, or diverse audiences looking up their own row | Use light borders or whitespace (let data stand out, not heavy gridlines). Right-align numbers, left-align text. |
| **Heatmap** | Table where relative magnitude should jump out visually | Encode values with single-hue color saturation + clear legend. |
| **Scatterplot** | Relationship / correlation between **two quantitative variables** | Highlight focal quadrant or outliers; add average reference lines if helpful. |
| **Line Graph** | **Continuous data** (especially trends over time) | Connect only continuous intervals; direct-label lines at the right end. |
| **Slopegraph** | Comparing **two time points** or **two conditions** across categories | Shows both absolute values and relative rate of change (slope) simultaneously. |
| **Vertical Bar Chart** | Comparing discrete categories (single or grouped series) | **MUST start y-axis at 0.** Order logically (chronological or sorted by value). Bar gap narrower than bar width. |
| **Stacked Vertical Bar** | Comparing totals AND sub-component shares across categories | Hard to compare middle/upper segments because they lack a common baseline — keep to few segments. |
| **Waterfall Chart** | Showing how a starting value increases/decreases to an ending value | Ideal for bridge analysis (budget, headcount, error breakdown). |
| **Horizontal Bar Chart** | Comparing categories with **long text labels** | **Preferred default for categorical data** — reads naturally left-to-right without diagonal text. Always start x-axis at 0. |
| **Stacked Horizontal Bar** | Survey / Likert-scale distributions (e.g., Disagree → Neutral → Agree) | Align extremes on left/right outer baselines for easy comparison. |
| **Square Area Graph** | Extreme magnitude differences (e.g., 100 vs. 10,000) | Use sparingly; human eyes judge 2D area less accurately than 1D length. |

### Visuals to Avoid
- **Pie Charts & Donut Charts:** Human eyes are bad at comparing angles and 2D areas. Replace with a **sorted horizontal bar chart** or **simple text**.
- **3D Charts:** Never use 3D effects — they distort bar heights/areas and add pure visual noise.
- **Secondary (Dual) Y-Axes:** Forces readers to mentally map which series belongs to which axis and invites misleading correlations. Replace with **two stacked/aligned panels sharing an x-axis** or direct data labels.

---

## Chapter 3 — Clutter Is Your Enemy!

### Cognitive Load
Every visual element on a page consumes working-memory capacity. **Clutter** is any visual element that takes up space without increasing understanding.

### Gestalt Principles of Visual Perception
1. **Proximity:** Objects close together are perceived as a group (use spacing instead of boxes/lines to group related items).
2. **Similarity:** Objects sharing color, shape, size, or orientation are perceived as related.
3. **Enclosure:** A subtle shaded region or soft border visually groups elements (e.g., shading a forecast region).
4. **Closure:** People mentally complete incomplete shapes — **remove outer chart borders and background fills**; the axes alone define the frame.
5. **Continuity:** Eyes follow the smoothest path — clean alignment creates invisible guide lines without drawing borders.
6. **Connection:** Physically connected objects (lines connecting points) are perceived as a strong group.

### Step-by-Step Decluttering Checklist
1. **Remove chart border** and background fill.
2. **Remove gridlines** (or make them faint `#E5E7EB` only if exact reading is essential).
3. **Remove data markers** on line charts unless highlighting specific focal points.
4. **Clean up axis labels:** Drop trailing `.00` zeros, use `K/M` abbreviations, remove diagonal/rotated text, remove redundant y-axis if direct data labels are shown.
5. **Label data directly:** Place series names next to the data instead of a separate legend box.
6. **Leverage consistent color:** Match the color of the direct label to the color of its series.
7. **Align elements cleanly:** Prefer crisp left-alignment of text and titles; avoid centered blocks of prose.
