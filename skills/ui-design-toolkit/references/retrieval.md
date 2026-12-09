# Retrieve design guidance

Use a focused search when the task needs a concrete design choice or a component or stack detail. The library covers common workflows, visual decisions, component behavior, data displays, and stack integration.

Resolve script paths from the installed directory containing `SKILL.md`. From that directory, use the commands below. From another working directory, replace the relative script path with its quoted absolute path. Python 3.9 or later is sufficient. The scripts read bundled files and print results.

```bash
python scripts/search.py "库存 管理后台" --domain workflow
python scripts/search.py "中文输入法 回车" --domain component
python scripts/search.py "ranking category" --domain chart --json
python scripts/search.py "react-native" --domain stack
```

| Domain | Read directly when a script runner is unavailable |
| --- | --- |
| `workflow` | [Product workflows](library/workflows.md) |
| `visual` | [Visual decisions](library/visuals.md) |
| `component` | [Components and interaction](library/components.md) |
| `chart` | [Data displays](library/data-views.md) |
| `stack` | [Stack integration](library/stacks.md) |

Use short terms describing the task, such as appointment booking, inventory operations, or modal focus. Chinese titles and tags also match within natural phrases. English matching uses complete words and resolves common plurals when the singular is in the library. Select a domain to resolve ambiguity. A result identifies its section, source file, matched terms, and guidance. Its score orders lexical matches within that query.

Read the returned guidance and decide whether it fits the requested task, platform, and installed framework version. A broad industry match can still be a poor fit for a particular screen. When no entry fits, use the relevant workflow reference and state the missing context or assumption. Use ordinary reasoning for requirements outside the library.

## Start a color system

For a new visual direction, inspect a bundled starter palette when it fits the brief. Existing brand tokens take precedence. The three starting points are `neutral`, `warm`, and `dark`.

```bash
python scripts/palette.py neutral
python scripts/palette.py dark --format json
```

CSS output contains semantic color variables. JSON output also includes computed contrast for the text, action text, critical-action text, border, and focus pairs. Each export checks those opaque sRGB pairs before printing. Adapt the roles to the project's theme and verify actual components, including opacity, overlays, interaction states, and adjacent colors. [WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

Use the output as a proposed input to the design system. Write it into the project's actual token source when that change is part of the task, then verify its consumers and generated output.
