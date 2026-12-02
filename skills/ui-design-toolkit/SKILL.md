---
name: ui-design-toolkit
description: Design, prototype, build, redesign, or review web, mobile, and desktop interfaces. Use for visual direction, responsive layouts, UI components, design systems, interaction and motion, or usability and accessibility audits. Also applies to Chinese requests such as 界面设计、页面改版、设计系统 and 无障碍审查.
license: MIT
---

# UI Design Toolkit

Start with the intended user, the task they need to complete, and the requested deliverable. For existing work, find the route or screen, its shared components and tokens, the normal preview or build command, and the path users take to reach it. Treat supplied references and existing design decisions as constraints. For new work, state any assumption that changes the direction or the scope. Clarify choices that would substantially change the user flow or deliverable when the project offers no answer.

## Choose the relevant guidance

| Task | Reference |
| --- | --- |
| Create a visual direction, redesign a page, or turn a brief, screenshot, or design file into a prototype | [Visual direction](references/visual-direction.md) |
| Build or adapt web screens, forms, tables, and interactive components | [Interface implementation](references/implementation.md) |
| Design or implement a native or hybrid mobile or desktop flow | [Platform interfaces](references/platform-interfaces.md) |
| Extend or document a shared system of tokens and components | [Design systems](references/design-system.md) |
| Add or review transitions, gestures, or motion | [Motion](references/motion.md) |
| Review an interface, triage usability or accessibility issues, or verify a material UI change | [Review and verification](references/audit.md) |

Read only what applies. For a focused correction, keep the change and verification local to that behavior. For requests framed as audits, critiques, or design-only work, provide the requested findings or design artifacts. Edit the product when the request calls for implementation or fixes.

## Work through the main flow

1. Identify the primary action and its success state. Use real content and data shapes when available. For a redesign, connect the proposed changes to friction in the existing flow. Preserve behavior and shared conventions outside the requested scope.
2. Make the design concrete. Decide what users see first, where the next action lives, and how the hierarchy works at the narrowest useful size. For open-ended work, choose a coherent direction based on the audience and content. Use a small real-content slice to settle the layout before repeating it across the product.
3. Build with the existing stack and primitives. Reuse the navigation, theme, and component APIs. Give changed interactions appropriate keyboard or platform input and feedback for the states they actually encounter. Match copy, imagery, and motion to the job of the interface.
4. Verify through the normal entry point. For changes to layout or interaction, exercise the main flow and the relevant narrow layout, input, and failure states. Use a browser or simulator when available. Report what you observed and identify checks that still need a running interface or device.

For a design handoff, include the affected screens, hierarchy, responsive or platform behavior, and the state transitions needed for implementation. For a prototype with mock behavior, mark the simulated steps and make the core path usable. For implementation, report the entry point, changes, and checks. For a review, group concrete findings by user impact and attach the evidence that supports each one.
