---
name: storytelling-with-data
description: >-
  Apply the 6-lesson Storytelling with Data framework (Cole Nussbaumer Knaflic)
  to plan, design, declutter, critique, and present data visualizations, slides,
  charts (matplotlib/seaborn/plotly), dashboards, and analytical reports. Use
  whenever the user asks to visualize data, improve a chart or slide deck,
  build a data-driven presentation, or craft a clear narrative from analysis.
---

# Storytelling with Data

Transform raw exploratory analysis into clear, persuasive explanatory communication using the six core lessons from *Storytelling with Data* (Cole Nussbaumer Knaflic).

## Core 6-Step Workflow

Always execute these six steps in order before writing chart code or building slides:

1. **Understand the Context** — Define **Who** (specific decision-maker, never "general audience"), **What** (exact action or decision required + tone), and **How** (live presentation vs. standalone slideument/report). Write a **3-Minute Story** and a single-sentence **Big Idea** (unique point of view + what's at stake + complete sentence), then **storyboard** on paper/outline before touching tools.
   - Deep reference: [01-context-and-storytelling.md](./references/01-context-and-storytelling.md)
2. **Choose an Appropriate Visual Display** — Match the chart to the communication goal: **Simple Text** (1–2 numbers), **Tables/Heatmaps** (multiple units/lookup), **Scatterplot** (x–y relationship), **Line/Slopegraph** (continuous time or 2-point comparison), **Bar/Horizontal Bar/Stacked Bar/Waterfall** (categorical comparison — **always start bar y-axis at zero**). **Avoid** pie charts, donut charts, 3D effects, and dual y-axes.
   - Deep reference: [02-visuals-and-decluttering.md](./references/02-visuals-and-decluttering.md)
3. **Eliminate Clutter** — Minimize cognitive load using **Gestalt principles** (proximity, similarity, enclosure, closure, continuity, connection). Strip chart borders, heavy gridlines, redundant data markers, unnecessary decimal places, and rotated labels. Replace separate legends with **direct data labels** next to series.
   - Deep reference: [02-visuals-and-decluttering.md](./references/02-visuals-and-decluttering.md)
4. **Focus Attention Where You Want It** — Push all background/context data to **muted gray** and apply **one strategic accent color** (plus bold/size/position) to the single takeaway you want the eye to hit first. Respect colorblindness (never rely on red vs. green alone).
   - Deep reference: [03-attention-and-design.md](./references/03-attention-and-design.md)
5. **Think Like a Designer** — Apply **Affordances** (highlight the important, de-emphasize the rest, create visual hierarchy), **Accessibility** (clean alignment, legible typography, generous white space, no jargon), and **Aesthetics** (intentional color palette, balanced margins).
   - Deep reference: [03-attention-and-design.md](./references/03-attention-and-design.md)
6. **Tell a Story** — Structure the narrative with a **Beginning** (context/plot), **Middle** (conflict, tension, twists, progressive reveal), and **End** (clear call to action). Verify both **Horizontal Logic** (reading slide action titles alone tells the full story) and **Vertical Logic** (every visual/bullet on a slide directly reinforces its title).
   - Deep reference: [01-context-and-storytelling.md](./references/01-context-and-storytelling.md) and [04-case-studies-and-critique.md](./references/04-case-studies-and-critique.md)

## Quick Execution Rules (Code & Slides)

When generating Python charts (`matplotlib`, `seaborn`, `plotly`) or slides (`python-pptx`, HTML):

- **Action Titles:** Never use passive topic titles like *"Sales by Quarter"*. Use takeaway titles like *"Q3 revenue grew 18% after launch"*.
- **Gray + 1 Accent Color:** Default all non-focal bars/lines to neutral gray (`#9CA3AF` / `#CBD5E1`), highlight only the focal series/bar with 1 saturated brand/accent color, and color-match the title/annotation keywords to that focal series.
- **Direct Labeling:** Place series names directly at the end of lines or inside/beside bars instead of forcing eye-travel to a distant legend box.
- **Zero-Baseline Bars:** Always enforce `ylim(bottom=0)` on bar charts; never truncate bar baselines.
- **Remove Chart Junk:** Hide top and right spines (`spines['top'].set_visible(False)`, `spines['right'].set_visible(False)`), remove or soften gridlines to faint light gray, avoid diagonal/vertical x-tick labels (switch to horizontal bar chart instead).
- **Progressive Reveal for Complex Charts:** On live presentations, introduce an empty/skeleton frame first, then context lines in gray, then the focal insight in accent color with callout annotations.

## Verification Checklist (Before Delivering Any Visual or Deck)

Run this 6-point audit before finalizing:

- [ ] **Big Idea Test:** Can the audience state the single takeaway and recommended action in one sentence?
- [ ] **3-Second Squint Test:** Squinting at the visual, does the focal insight pop out immediately via color/contrast/size?
- [ ] **Zero-Clutter Test:** Are borders, heavy gridlines, redundant legends, 3D effects, and unnecessary decimals removed?
- [ ] **Zero-Baseline & Integrity Test:** Do all bar charts start at 0? Are dual y-axes and pie/donut charts avoided?
- [ ] **Horizontal Logic Test:** Do the slide titles alone (read sequentially) tell a coherent Beginning → Middle → End story?
- [ ] **Fresh-Perspective Test:** Is every jargon term explained or replaced with plain language accessible to the target audience?
