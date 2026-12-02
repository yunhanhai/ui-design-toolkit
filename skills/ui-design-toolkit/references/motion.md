# Motion

Name what the movement communicates. A small state change may need immediate feedback, a transition may preserve spatial context, and a progress indicator may communicate a wait. Use the product’s motion defaults where they already serve that purpose. Prefer brief, interruptible feedback for frequent actions and reserve longer sequences for a meaningful change of view or a deliberate expressive moment.

- Define the start, end, and interruption behavior before choosing a curve. On repeated input, settle on the latest intended state. For an exit animation, make the control’s focus and pointer behavior agree with its lifecycle.
- Keep gestures reversible and provide a visible alternative for drag or swipe actions. Match the direction of movement to the UI model. Keep controls reachable while transitions run.
- Prefer animating transform and opacity where they preserve the effect. When layout animation is integral to the design, measure the actual interaction with the browser or platform profiler. Check rapid toggles and avoid shifting nearby actionable controls without a clear reason.
- Honor reduced-motion settings. Use a stable or simpler alternative for sweeping movement, parallax, and background loops. Preserve the feedback, hierarchy, and final state in the reduced-motion path. Provide pause or stop controls for relevant ongoing animation and media.
- Verify the animated and reduced paths through real input. If fixing latency or jank, report where it occurred and the measurement or repeatable observation that supports the fix.
