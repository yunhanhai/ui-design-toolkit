# Review and verification

Begin with the requested surface and a representative user task. Follow the task from its normal entry point to a visible result. On each relevant state, inspect hierarchy, content clarity, and interaction feedback alongside accessibility. Use source review to locate causes, automated checks to surface likely defects, and runtime interaction to verify user-visible behavior.

## Pick checks against the change

| Area | How to verify |
| --- | --- |
| Task flow | Complete the main action with believable data. Exercise a relevant branch such as a retry, canceled dialog, empty result, or invalid form. |
| Responsiveness | Compare the intended wide and narrow layouts with long content. If WCAG reflow applies, check the equivalent of 320 CSS px for vertically scrolling content or 256 CSS px in height for horizontally scrolling content, with exceptions for parts that require two dimensions. |
| Keyboard | Tab and Shift+Tab through the actual route. Check visible focus, logical order, activation, escape behavior where expected, and focus after a modal closes or a control is removed. Check overlays and sticky UI for obscured focus. |
| Names and announcements | Inspect accessibility roles, names, state, and relationships. For dynamic feedback, verify that errors and status changes can be perceived without moving focus unnecessarily. |
| Contrast and cues | For WCAG AA, verify 4.5∶1 for normal text or 3∶1 for large text, subject to the criterion’s exceptions. Verify 3∶1 for applicable visual indicators of controls and states against adjacent colors. Check cues that rely on color. |
| Pointer targets | For WCAG 2.2 AA, check the 24 × 24 CSS px minimum target size or a valid exception such as sufficient target spacing. For native sizing, use the platform guidance. |
| Motion | Exercise the OS or browser reduced-motion setting. Verify feedback and completion in both paths and check fast repeat input if timing changes. |

Pick checks that can demonstrate the outcome. For a CSS layout change, capture the affected viewports and inspect overflow and focus visibility. For a state or interaction change, exercise the main path plus the changed branch. If there is no browser or device, use the project’s available checks and describe the remaining runtime gap.

## Report findings the user can reproduce

Order findings by impact and scope. A blocked primary task or inaccessible critical action takes priority over a visual inconsistency. For each finding include the affected screen or code, conditions or steps, observable result, user impact, and a specific correction. Anchor visual comparisons to a route, viewport, and state. Distinguish a source-level observation from a runtime result, and report unverified scenarios with their conditions.

Reference for formal web audits [WCAG 2.2](https://www.w3.org/TR/WCAG22/).
