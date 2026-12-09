# Visual direction

Use the brief to decide what a user should notice, understand, and do, in that order. Name the concrete decisions that achieve this. For example, a monitoring dashboard can put service health and the time window on the same line, reserve warning color for actual incidents, and align comparable values by decimal place.

For a new screen, identify its workflow before choosing an aesthetic. A healthcare product may need a patient booking flow, a staff queue, or a public service page. Use [Product workflows](library/workflows.md) to resolve that structure and [Visual decisions](library/visuals.md) for typography, density, color roles, and image treatment. The entries can also be searched through [Retrieve design guidance](retrieval.md).

## Choose a direction

- Extract a few transferable decisions from each reference, such as type rhythm, content density, navigation model, image treatment, or feedback. Interpret them through the product’s brand and task. Make the layout and assets distinct from proprietary references unless the user owns the design or has permission to reproduce it.
- Give each surface a focal point. A launch page might need one strong visual and a primary action. A workflow screen might need a compact toolbar and the current task in full view. A settings screen usually benefits from readable labels, short groups, and clear save behavior.
- Ground visual character in real content. Type, composition, spacing, and image choice can carry the direction. Remove ornamental badges, numbering, duplicated headlines, and copy that repeats what the controls already communicate. Keep status and destructive-action cues clear across themes.
- Follow existing fonts and brand assets when supplied. For a new multilingual interface, preview the real Chinese, Latin, and numeric text together. Long labels, fallback fonts, and mixed-script line breaks can change the usable width. Use a bitmap when photography or illustration carries information and select imagery with a clear purpose.
- Keep a prototype proportionate. Use representative data and a believable success or failure branch for the core interaction. Label mock behavior at the point where fidelity matters, such as before a simulated purchase or upload.

## Fit the surface to the task

| Surface | Decision to make early |
| --- | --- |
| Landing page | Decide what evidence a new visitor needs before the primary action. Put that evidence near the claim it supports. |
| Dashboard | Choose the comparison the audience needs to make. Give it a date range, units, and a consistent baseline, then place the breakdown beside the metric it explains. |
| Settings or form | Make the current value and whether edits are pending, saved, or blocked easy to see. Group controls by the user’s decision. |
| Multi-step flow | Decide what users can revise and what gets committed at each step. Preserve progress when they go back if the product supports it. |

If the design calls for comparing directions, keep the task, copy, and data stable across versions. Change the composition or emphasis that the decision depends on and describe the tradeoff in terms of the actual users and their task.

## Rework an existing interface

Start from the user-visible defect or requested change. Observe one complete flow and locate the shared patterns that already work. Decide what to adjust first based on task friction, then use the existing tokens and component patterns to make the smallest coherent change. Use the same route, content, and viewport for a before-and-after comparison. When the brief calls for broad redesign, record which navigation, actions, data, and state behavior need to carry forward.

## Use design references in implementation

Establish which details are acceptance criteria and which are inspiration. For a supplied design to implement, open the specified frame, variant, or screenshot and record its viewport, theme, and states. Use the brief or existing behavior to resolve interactions and layouts missing from a static reference. Inspect existing components before mapping the design to code. Compare at the reference size and exercise the layout with real content at a second relevant width. When a reference is unavailable, ground provisional decisions in the materials you can inspect and state the assumptions that affect fidelity.
