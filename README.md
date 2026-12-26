# KERNEX

<img src="kernex-logo.png" alt="KERNEX logo" width="200">

**AI-Assisted Kernel Exploitation Reasoning System**

> Status: currently in early development — V1 scaffolding in progress. Not yet functional. See [Project Status](#project-status) below.

---

## What this is

KERNEX is a reasoning system for Linux kernel vulnerability exploitability analysis. Given kernel source, a patch, or a crash log, it produces a structured assessment: vulnerability classification, root cause, exploitability likelihood, reachable primitives, constraints, and recommended next steps — grounded in a curated knowledge base of real exploitation patterns, not model memory.

**It is not:**

- a vulnerability scanner
- an automated exploit generator
- a "push button → root shell" tool

**It is:**
a reasoning engine that helps a researcher decide whether a bug is worth their time, why, and where to look next.

## Why

Kernel exploitation isn't bottlenecked by a shortage of bugs. It's bottlenecked by time, cognitive load, and knowledge that's scattered across blog posts, old writeups, and private notes with no structured, queryable form. Triage — "is this worth pursuing?" — can eat hours or days per bug, and the barrier to entry stays high because reasoning gets hidden instead of taught. KERNEX exists to make that reasoning explicit, reusable, and faster to apply.

## How it works

A six-stage pipeline:

```
input → preprocessing → retrieval → reasoning → validation → output
                              ↑           │
                              └── retry ──┘
```

1. **Input** — accepts kernel C source, a patch/diff, or a crash log
2. **Preprocessing** — extracts structure: functions, alloc/free patterns, dangerous operations
3. **Retrieval** — embeds the input and pulls the most relevant patterns from the knowledge base (FAISS)
4. **Reasoning** — an LLM reasons over the input and retrieved context under a strict, grounded system prompt
5. **Validation** — checks the output references real code elements and follows the required structure; rejects and retries on failure
6. **Output** — a fixed six-section report: type, root cause, exploitability, primitives, constraints, next steps

The knowledge base is the core asset. Each entry encodes an abstract exploitation _pattern_ — not a CVE summary — with its conditions, the primitives it unlocks, and a verified real-world example. Retrieval matches against these patterns, not raw text.

## Project status

KERNEX is being built in public, in strict version scope — depth before breadth. Current focus:

| Version | Scope                                                       | Status          |
| ------- | ----------------------------------------------------------- | --------------- |
| **V1**  | UAF only, manual code input, 25–30 hand-verified KB entries | **in progress** |
| V2      | Patch/diff + crash log input                                | planned         |
| V3      | Explicit primitive-chain reasoning, more vuln classes       | planned         |
| V4      | Conversational follow-up                                    | planned         |
| V5      | Fuzzer/static-analysis integration, batch triage            | planned         |
| V6      | Community-contributed knowledge base, benchmarking          | planned         |

Nothing in this repo produces a real analysis yet. The pipeline modules are scaffolded; the knowledge base is being written one verified entry at a time. Progress and reasoning behind each decision are documented as they happen — see the writeups linked below.

## Project structure

```
kernex/
├── kernex/                  # main package
│   ├── ingest/              # input detection + loading
│   ├── preprocessing/       # structure extraction
│   ├── knowledge/           # KB schema, embedding, retrieval
│   ├── reasoning/           # LLM reasoning engine + prompts
│   ├── validation/          # output grounding checks
│   ├── output/              # formatting + export
│   └── cli/                 # `kernex analyze` entrypoint
├── data/
│   ├── kb/                  # knowledge base entries (JSON)
│   ├── test_cases/          # held-out CVEs for evaluation
│   └── faiss_index/         # generated, not committed
├── scripts/                 # index builds, schema gen, eval
├── tests/
└── docs/                    # architecture notes, KB authoring guide
```

## Planned usage

```bash
kernex analyze vuln.c --type code
kernex analyze fix.patch --type diff      # V2
kernex analyze crash.log --type crash     # V2
```

Not functional yet — placeholder for when V1 reaches a working state.

## Knowledge base philosophy

This project treats exploitation knowledge as something to be _encoded_, not collected. Every entry is written by hand from a fully read patch and writeup — never generated or scraped — and validated against a strict schema before it's trusted. A smaller, rigorously verified knowledge base is worth more than a large shallow one; retrieval quality depends entirely on it.

## Contributing

Not open to external contributions yet — V1 is a solo, build to prove the core reasoning approach works before scope expands. That may change at V6.

## Legal / Ethical

This project exists to advance understanding of kernel security, not to enable harm. All research referenced or encoded here is drawn from publicly disclosed vulnerabilities and responsibly published writeups. Nothing in this repository is intended to be used against any system without the explicit authorization of its owner. You are responsible for how you use what's here.

## License

MIT — see [`LICENSE`](LICENSE).
