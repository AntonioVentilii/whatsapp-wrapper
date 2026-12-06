# Agent docs

The long form behind [`AGENTS.md`](../../AGENTS.md). Read `AGENTS.md` first, then only the page you
need. The common rules are in the code standard,
[`docs/ai/code-standard.md`](./code-standard.md); these pages add what is
specific to this one.

```
docs/ai/
├── README.md            you are here
├── code-standard.md     the code standard: the numbered rules and the truth hierarchy
├── governance.md        protected paths, what needs asking, the meta-update map
├── structure.md         the modules, where new code goes, the direction of imports
├── patterns.md          requests, payloads, errors, media, the database; anti-patterns
├── reusability.md       the catalog of classes, helpers and constants that already exist
├── testing.md           the unit tests and how to verify a change
├── pr-and-ci.md         title, body, CI, what to run before opening a PR
└── workflows/
    ├── add-message-type.md
    └── release.md
```

The [`README.md`](../../README.md) at the root is for people using the library; these pages do not
repeat it.
