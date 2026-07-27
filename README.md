# ux-design-skills

A collection of **8 UX & product-design skills** for [Claude](https://claude.com/claude-code) - reusable, self-contained guidance that helps Claude do real UX work: usability testing, heuristic and accessibility audits, personas, competitive analysis, design critique, inclusive design, and startup pitches.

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
| [`startup-pitch-kit`](skills/startup-pitch-kit) | Investor pitch deck, teaser, and elevator pitch from a business description |
| [`accessibility-review`](skills/accessibility-review) | WCAG / IBM accessibility audit with prioritized, criterion-mapped fixes |
| [`competitive-analysis`](skills/competitive-analysis) | Decision-driving competitive teardown (not a neutral feature grid) |
| [`inclusive-design`](skills/inclusive-design) | Inclusive & equitable design review + 'copy that cares' - works in any language |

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
