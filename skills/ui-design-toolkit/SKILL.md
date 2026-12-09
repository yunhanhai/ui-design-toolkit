---
name: ui-design-toolkit
description: Design, prototype, implement, redesign, or audit web, mobile, and desktop UI. Includes searchable guidance for workflows, visual decisions, components, charts, and stack integration, plus starter color tokens. Use for 界面设计、页面改版、交互原型、设计系统、响应式布局 and 无障碍审查.
license: MIT
---

# UI Design Toolkit

Identify the intended user, the main task, and the requested deliverable. For an audit or critique, use the review guide and deliver findings. For a design-only request, work in the requested design medium. Build or edit the interface when implementation or fixes are in scope.

## Choose the relevant guidance

| Task | Reference |
| --- | --- |
| Find a concrete workflow, visual, component, chart, or stack recommendation | [Retrieve design guidance](references/retrieval.md) |
| Choose a visual direction, redesign a page, or work from a brief, screenshot, or design file | [Visual direction](references/visual-direction.md) |
| Build or adapt web screens, forms, tables, and interactive components | [Interface implementation](references/implementation.md) |
| Design or implement a native or hybrid mobile or desktop flow | [Platform interfaces](references/platform-interfaces.md) |
| Extend or document a shared system of tokens and components | [Design systems](references/design-system.md) |
| Add or review transitions, gestures, or motion | [Motion](references/motion.md) |
| Review usability or accessibility, or verify a material layout or interaction change | [Review and verification](references/audit.md) |

Read the references that apply to the deliverable. For example, implementing a supplied design uses visual direction and the relevant web or native implementation guide. Review or repair a focused defect at its normal entry point using checks specific to that behavior.

## Work through the main flow

1. Locate the route, the task users complete, and the normal preview or build command. Read existing tokens and design decisions. Inspect the manifest and installed versions before applying stack guidance. For a defect, reproduce it when possible and identify what counts as success.
2. For design work, choose the screen structure from the task, such as booking, monitoring, or editing records. Use the brief, brand, and real content to decide hierarchy, density, typography, and color roles. State assumptions that materially affect the flow or deliverable. Search the bundled library when a concrete choice needs support.
3. For implementation, reuse project navigation, tokens, and component APIs. Keep behavior outside the requested change intact. Give changed interactions appropriate input and feedback for the states they can reach.
4. Verify the requested outcome with the project’s tools. Compare before and after under the same conditions for a visual or interaction fix. For reviews and handoffs, attach evidence to findings or acceptance criteria and identify checks still pending.

For a design handoff, include the affected screens, hierarchy, responsive or platform behavior, and the state transitions needed for implementation. For a prototype with mock behavior, mark the simulated steps and make the core path usable. For implementation, report the entry point, changes, and checks.
