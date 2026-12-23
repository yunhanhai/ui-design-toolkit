# Review and verification

Begin with the requested surface and a representative task. Record the route or screen, state or fixture, and input method. Check hierarchy, content clarity, interaction feedback, and accessibility where they affect the task. If the request includes fixes, use the same task and conditions before and after the change.

## Pick checks against the change

| Area | How to verify |
| --- | --- |
| Task flow | Complete the main action with believable data. Exercise a relevant branch such as a retry, canceled dialog, empty result, or invalid form. |
| Responsiveness | Compare intended wide and narrow layouts with long content. For WCAG reflow, check for lost content or two-axis scrolling at the equivalent of 320 CSS px wide on vertically scrolling pages or 256 CSS px tall on horizontally scrolling pages. Apply exceptions to content that requires a two-dimensional layout. |
| Chart resizing | Resize the panel at a fixed viewport, then enter and exit fullscreen. Check visible bounds, labels, controls and the chart's final size after the layout settles. See [chart resizing](library/data-views.md). |
| Image gallery | Reorder images, save and reopen. Check the cover and order. Open the third thumbnail with all images present, then with the second unavailable. Both times, verify that the viewer starts on the third image and restores focus on close. See [gallery checks](library/components.md). |
| Keyboard | Tab and Shift+Tab through the actual route. Check visible focus, logical order, activation, escape behavior where expected, and focus after a modal closes or a control is removed. Check overlays and sticky UI for obscured focus. |
| Names and announcements | Inspect accessibility roles, names, state, and relationships. For dynamic feedback, verify that errors and status changes can be perceived without moving focus unnecessarily. |
| Contrast and cues | For WCAG AA, verify 4.5∶1 for normal text or 3∶1 for large text, subject to the criterion’s exceptions. Check the rendered color pair in the relevant state and theme. Verify 3∶1 against adjacent colors for applicable visual cues required to identify controls or states. Make sure equivalent information is available when color conveys meaning. |
| Pointer targets | For WCAG 2.2 AA, check the 24 × 24 CSS px minimum target size or a valid exception such as sufficient target spacing. For native sizing, use the platform guidance. |
| Motion | Exercise the OS or browser reduced-motion setting. Verify feedback and completion in both paths and check fast repeat input if timing changes. |

Pick checks that can demonstrate the outcome. For a layout change, inspect overflow and focus visibility around the affected widths. For an interaction change, run the main path and the affected branch. Inspect the accessibility tree for exposed roles, names, and states. When announcements matter and a screen reader is available, verify what it announces.

## Report findings the user can reproduce

Order findings by impact and scope. For each finding include the affected screen or code, reproduction conditions, observed result, user impact, and a specific correction. Anchor visual comparisons to a route, viewport, and state. Label evidence as source inspection, an automated check, or an observed browser or device result. For a formal accessibility review, name the applicable criteria and report coverage, including checks still pending.

Use the relevant success criteria and their exceptions for formal web audits. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).
