# Platform interfaces

Start from the repository’s platform and navigation conventions. Preserve system back behavior, platform controls, and expected gestures. For a shared flow, agree on the user outcome and allow platform-appropriate navigation, typography, and controls.

## Mobile

- Choose the reachable location of the primary action based on use in context. Reserve space for system bars, the keyboard, and any fixed action area. Test scrolling to the final field and tapping the primary action with the software keyboard open.
- Measure the interactive region around the control. Apple’s Human Interface Guidelines list 44 × 44 pt as the default control size and 28 × 28 pt as the minimum for iOS and iPadOS. Android recommends touch targets of at least 48 × 48 dp. For mobile web surfaces, use the applicable web criteria.
- Test Android Back and the relevant iOS back gesture with modals, nested navigation, and deferred edits. Give swipe, drag, and multi-touch actions a visible equivalent where users need it. Use descriptive accessibility labels and keep related touch and reading order coherent.
- Use scalable platform text and verify an enlarged text setting. Include narrow devices, date and number formats, right-to-left layout when supported, and genuine long labels. Use a tablet or landscape pass when the app supports those orientations or form factors.
- Provide useful outcomes for permission denial, slow or unavailable networks, and interrupted actions when the flow can encounter them. Keep feedback specific to the screen. Verify that the user can resume or recover where the underlying app supports it.

Record the platform, device or simulator, and scale setting used for runtime checks. With a browser-only preview, identify platform behavior that still needs native verification.

## Desktop

- Use the application’s menus, window chrome, and shortcut conventions. Keep shortcuts discoverable and check platform modifiers, conflicts with system shortcuts, and focus after closing secondary windows.
- Test the smallest supported window and system text or display scaling. Keep the current task usable with split panes, dialogs, overflow, and the application’s normal restore behavior if they are part of the change.
- Give secondary actions a visible or menu-based path when a context menu, drag-and-drop, or hover also exposes them. Check which pane owns keyboard focus after navigation or an item is removed.

## Platform guidance

- [Apple Human Interface Guidelines for accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility guidance for touch targets](https://developer.android.com/guide/topics/ui/accessibility/apps#touch-targets)
