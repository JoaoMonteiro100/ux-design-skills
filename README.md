# ux-design-skills

A collection of **7 UX & product-design skills** for [Claude](https://claude.com/claude-code) - reusable, self-contained guidance that helps Claude do real UX work: usability testing, heuristic and accessibility audits, personas, competitive analysis, design critique, and inclusive design.

Each skill is a single `SKILL.md` that loads into context when your request matches it. They're written to be **useful to anyone**, not just their author - original wording, no copyrighted or confidential material, and a sensitivity note where the domain calls for one.

> Looking for requirements engineering? My deeper, standalone skill for turning vague ideas into
> traceable user stories lives in its own repo: **[idea-to-stories](https://github.com/JoaoMonteiro100/idea-to-stories)**.

## The skills

| Skill | What it does |
|---|---|
| [`ux-usability-study`](skills/ux-usability-study) | Plan and run a moderated usability study end to end |
| [`heuristic-evaluation`](skills/heuristic-evaluation) | Expert usability inspection (UX audit) against established heuristics |
| [`persona-builder`](skills/persona-builder) | Evidence-based UX personas + a research discussion guide |
| [`design-fundamentals`](skills/design-fundamentals) | A working reference for visual & graphic design decisions |
| [`accessibility-review`](skills/accessibility-review) | WCAG / IBM accessibility audit with prioritized, criterion-mapped fixes |
| [`competitive-analysis`](skills/competitive-analysis) | Decision-driving competitive teardown (not a neutral feature grid) |
| [`inclusive-design`](skills/inclusive-design) | Inclusive & equitable design review + 'copy that cares' - works in any language |

Some skills bundle small **helper scripts** they run instead of eyeballing — exact WCAG contrast ratios and readability (accessibility-review), System Usability Scale scoring and the problem-discovery sample-size curve (ux-usability-study), and type-scale / color-ramp generation (design-fundamentals). For the automated portion of accessibility, the skill points you to free tools like axe and Lighthouse rather than reinventing them.

## Composing these skills

They're designed to work together across a product-design lifecycle, not just in isolation:

```
    persona-builder ──▶ ux-usability-study ──▶ (synthesis / findings)
          │                    │                        │
          ▼                    ▼                        ▼
  competitive-analysis   design-fundamentals    heuristic-evaluation
                                                 accessibility-review
                                                 inclusive-design
```

A typical flow: define who you're serving (**persona-builder**) and the landscape you're serving them in (**competitive-analysis**) → test the experience with real users (**ux-usability-study**) → and audit it from three expert angles — usability (**heuristic-evaluation**), accessibility (**accessibility-review**), and inclusion (**inclusive-design**) — with **design-fundamentals** as the reference underneath. Each skill's own README lists what it pairs with.

## Install

Skills are plain folders. Copy the ones you want into your Claude skills directory:

```bash
git clone https://github.com/JoaoMonteiro100/ux-design-skills.git
cp -r ux-design-skills/skills/inclusive-design ~/.claude/skills/inclusive-design
```

Claude Code looks for skills in `~/.claude/skills/` (personal) and `.claude/skills/` (per-project). Each skill's own README has the same one-liner install.

## How these were built

These weren't just written - each was **evaluated**. Every skill was tested against realistic prompts in two conditions (with the skill vs. baseline), graded against explicit criteria, and - where the evaluation exposed a gap - sharpened and re-verified. Boundary cases (e.g. "is this really a usability test, or user-testing synthesis?") were used to check that each skill stays in its lane rather than over-applying itself.

## License

[MIT](LICENSE) (c) 2026 João Monteiro
