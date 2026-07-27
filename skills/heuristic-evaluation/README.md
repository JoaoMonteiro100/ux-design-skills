# heuristic-evaluation

> Expert usability inspection (UX audit) against established heuristics

Runs an expert heuristic evaluation of an interface against usability principles (Nielsen's 10 and domain-appropriate supplements), logs issues with a consistent severity rating, and produces a prioritized findings report with concrete fixes.

## Use it when

- you want to audit or critique an interface's usability without recruiting users
- you need a UX audit, expert review, or to know which heuristic a screen violates

## Example

> Run a heuristic evaluation of our dashboard onboarding and write it up so I can hand it to my team.

## Install

Copy this skill folder into your Claude skills directory:

```bash
# personal (all projects)
cp -r skills/heuristic-evaluation ~/.claude/skills/heuristic-evaluation
# or per-project
cp -r skills/heuristic-evaluation .claude/skills/heuristic-evaluation
```

The skill triggers automatically when your request matches its description; you can also invoke it by name.

## License

MIT - see the [repository LICENSE](../../LICENSE). Part of the [ux-design-skills](../../README.md) collection by João Monteiro.
