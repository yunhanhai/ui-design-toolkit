# Interface implementation

## Structure and responsiveness

- Use the product’s normal route and component library. Reuse semantic HTML and tested primitives for dialogs, menus, select controls, and tabs. Verify that custom triggers, labels, and focus behavior remain wired after restyling.
- Let content determine when layout changes. Decide how navigation, filters, or a secondary panel collapse while keeping primary actions and errors reachable. Test a width close to the breakpoint, a long label, and values that grow beyond the typical example. On a dense table, preserve column relationships and expose overflow on the table region when the data requires two dimensions.
- Keep UI text and layout flexible enough for real names, translated labels, and text resizing. Align comparable numbers and make units, time ranges, and sorting visible in data views. In a chart, expose exact values where needed and pair color with a label, shape, or another distinct cue.
- Reuse local state and data APIs. For existing screens, preserve deep links, query parameters, scroll and focus behavior, and forms that retain user input where those contracts already exist.

## Represent meaningful states

| State | Implementation behavior |
| --- | --- |
| Initial load | Reserve useful space when layout shift would interrupt scanning. Announce progress if the user needs to act or wait. |
| Refresh or filter change | Keep usable content visible while indicating progress where it matters. If prior results stay visible during a filter change, indicate that an update is pending. Apply a response to the visible results only if it still belongs to the latest request. |
| No data or no matches | Explain which condition applies and give an action that can resolve it, such as creating the first record or clearing filters. |
| Invalid input | Associate the message with the field. Preserve the entry and provide a clear correction. For a long form, help users reach the first problem. |
| Failed or interrupted request | Preserve recoverable work and expose retry or a next step when available. Use wording appropriate to the application’s actual recovery behavior. |
| Success | Confirm the effect where the user expects to see it. Preserve a predictable next focus position when the action removes or replaces the active element. |

Apply the rows that match the changed UI. A custom modal needs a name, an appropriate initial focus target, background inertness, a clear close path, and return focus to the trigger or a logical successor. For asynchronous actions, block unsafe duplicate submissions where relevant and make the outcome visible to assistive technology. Verify the normal path and affected states, such as two rapid filter changes with the older response arriving last.

For component-specific behavior, consult [Components and interaction](library/components.md). It covers IME composition, comboboxes, table selection, request races, and focus after removal. For framework integration, use [Stack integration](library/stacks.md) after inspecting the installed version. For charts and metric displays, use [Data displays](library/data-views.md) to establish units, missing-data behavior, and the comparison the user needs.
