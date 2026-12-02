# System Design Handbook

A practical engineering handbook for designing, building, and scaling modern software and AI systems through technical notes, hands-on labs, architecture patterns, and real-world case studies.

## Start here

- [Learning roadmap](ROADMAP.md)
- [Progress tracker](PROGRESS.md)
- [Day 01: Client–Server](01-foundations/01-client-server/README.md)
- [Real-world case studies](08-case-studies/README.md)
- [Resources](resources/README.md)
- [Templates](templates/README.md)

## Ordered handbook

Follow numbered domains and globally numbered topics. Numbers indicate learning order, not completion.

| Phase | Domain | Topics |
| --- | --- | --- |
| 01 | [Foundations](01-foundations/README.md) | 01–09 |
| 02 | [Distributed Systems](02-distributed-systems/README.md) | 10–15 |
| 03 | [Software Architecture](03-software-architecture/README.md) | 16–19 |
| 04 | [Production Engineering](04-production-engineering/README.md) | 20–25 |
| 05 | [Data Engineering](05-data-engineering/README.md) | 26–28 |
| 06 | [AI System Design](06-ai-system-design/README.md) | 29–36 |
| 07 | [End-to-End Systems](07-end-to-end-systems/README.md) | 37–43 |
| 08 | [Real-World Case Studies](08-case-studies/README.md) | 44–44 |

## Topic structure

Organize by domain, then by topic, then by learning artifact. Keep related material together. Create artifact folders only when useful.

```text
01-foundations/
└── 07-caching/
    ├── README.md
    ├── notes/
    ├── labs/
    │   └── experiment-name/
    │       ├── README.md
    │       ├── source-code
    │       └── results.md
    ├── designs/
    ├── patterns/
    ├── diagrams/
    ├── case-studies/
    ├── papers/
    ├── cheat-sheets/
    └── projects/
```

The topic README serves as the local table of contents. Use lowercase kebab-case paths, English technical names, and relative links. Keep diagrams next to the content they explain, using Mermaid when convenient. Do not duplicate notes across domains; cross-link them.

## Workflow

Read → write notes → run a focused experiment → design a system → review trade-offs and failures → record evidence.

- Labs: reproducible code, prerequisites, run commands, expected behavior, actual measurements and limitations.
- Designs: requirements, capacity estimates, APIs, data model, architecture, failures and trade-offs.
- Projects: implementation, architecture decisions, setup, tests and limitations.
- Case studies and papers: cite original sources and distinguish facts from interpretation.
- Original cross-topic designs and large projects belong in 07-end-to-end-systems; topic-specific ones stay within their topic.
- Real-world system case studies and their reconstructions belong in the root 08-case-studies directory. Topic-specific case studies may stay within their topic; link rather than duplicate.
- Use [templates](templates/README.md); never commit secrets, private data or proprietary materials.

This handbook is a work in progress. Planned topics do not represent completed study.
