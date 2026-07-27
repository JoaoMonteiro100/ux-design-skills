# accessibility-review

> WCAG / IBM accessibility audit with prioritized, criterion-mapped fixes

Audits a product against WCAG (POUR / A-AA-AAA) and IBM's accessibility guidance, maps each issue to the specific success criterion it fails, rates severity, and gives concrete fixes - honest about what still needs manual and assistive-technology testing.

## Use it when

- you want an accessibility review, a11y audit, or WCAG / Section 508 / EN 301 549 check
- you need to fix contrast, keyboard, screen-reader, focus, alt-text, form-label, or ARIA issues

## Example

> Review our checkout form for accessibility and write it up so my devs can fix it.

## Install

Copy this skill folder into your Claude skills directory:

```bash
# personal (all projects)
cp -r skills/accessibility-review ~/.claude/skills/accessibility-review
# or per-project
cp -r skills/accessibility-review .claude/skills/accessibility-review
```

The skill triggers automatically when your request matches its description; you can also invoke it by name.

## License

MIT - see the [repository LICENSE](../../LICENSE). Part of the [ux-design-skills](../../README.md) collection by João Monteiro.
