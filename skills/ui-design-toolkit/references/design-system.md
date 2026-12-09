# Design systems

Use this for changes that need to stay coherent across screens, components, or themes. Start from the project’s system of record. Find the token source, generated output, component docs, and current theme or mode behavior before editing.

- Separate low-level values from semantic roles when the existing system supports it. Values express a palette or scale. Roles express intent such as text on a surface, muted text, a border, a focus indicator, or a critical action. Add a component token when a shared role cannot express a recurring requirement. Update generated output through the project’s workflow.
- Define text and background roles together. Check actual contrast pairs in each supported theme and include pressed, focus, and error states where the flow exposes them. Add type, spacing, radius, elevation, or motion scales only where a shared choice would replace repeated local decisions.
- Prefer extending a reused pattern once you can describe its states, content constraints, and consumers. Keep interaction state separate from visual emphasis where the component API permits it. Include focus, read-only or disabled behavior, and loading where the component supports those states.
- For extraction from existing screens, inventory the recurring variants and find what each variation means. Keep intentional variation such as dense data display or a critical confirmation. Map duplicates to one role or component and migrate representative consumers before broad replacement.
- When the user requests documentation, capture the current token names and meanings, supported variants, and a small sample using real components. Update the project’s design document or component docs. If the project and requester have no preferred format, a concise Markdown design document with links to the token and component sources works well.

For a shared component change, check an existing consumer and a changed consumer at relevant widths and theme settings. Verify generated output or component docs when they are part of the project’s normal build.

## Carry decisions across screens

For a multi-screen design or requested handoff, record the decisions in the project's existing design document. Keep the token source as the executable definition and link to it. When there is no existing format, use a short document such as `DESIGN.md` with the fields below, keeping only the fields relevant to the work.

| Field | What to record |
| --- | --- |
| Context | Main user task, supported platforms, languages, and input methods |
| Direction | Content hierarchy, density, type roles, imagery, and the reason for the choice |
| Source | Token and component files that define the implemented values |
| Shared behavior | Navigation, input, feedback, and state conventions |
| Screen differences | A justified page-specific change and the shared rules it still uses |
| Verification | Routes, states, viewports or devices checked, and remaining checks |

Read this document before extending the next screen. Update the affected decision when a requirement changes and reconcile it with the code. Preserve intentional exceptions and document their scope. Use a starter palette from [Retrieve design guidance](retrieval.md) only when it fits the task, then map it into the existing token architecture.
