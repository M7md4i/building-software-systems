# System Design Handbook

A practical engineering handbook for designing, building, and scaling modern software and AI systems through technical notes, hands-on labs, architecture patterns, and real-world case studies.

## Start here

- [Learning roadmap](ROADMAP.md)
- [Progress tracker](PROGRESS.md)
- [Day 01: Client–Server](foundations/client-server/README.md)
- [Real-world case studies](case-studies/README.md)
- [Resources](resources/README.md)
- [Templates](templates/README.md)

## Handbook

| Domain | Scope |
| --- | --- |
| [foundations](foundations/README.md) | Core concepts and building blocks for designing systems. |
| [distributed-systems](distributed-systems/README.md) | Coordination, consistency and failure across networked nodes. |
| [software-architecture](software-architecture/README.md) | Structure, boundaries, design decisions and architecture trade-offs. |
| [production-engineering](production-engineering/README.md) | Operate, secure, measure and improve systems in production. |
| [data-engineering](data-engineering/README.md) | Data movement, storage, processing and governance. |
| [ai-system-design](ai-system-design/README.md) | Design and operate machine learning and LLM-powered systems. |
| [end-to-end-systems](end-to-end-systems/README.md) | Cross-topic original system designs and substantial implementations. |
| [case-studies](case-studies/README.md) | Study real production systems, reconstruct selected designs, and implement and test local prototypes. |

## Topic structure

Organize by domain, then by topic, then by learning artifact. Keep related material together. Create artifact folders only when useful.

```text
foundations/
└── caching/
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
- Original cross-topic designs and large projects belong in end-to-end-systems; topic-specific ones stay within their topic.
- Real-world system case studies and their reconstructions belong in the root case-studies directory. Topic-specific case studies may stay within their topic; link rather than duplicate.
- Use [templates](templates/README.md); never commit secrets, private data or proprietary materials.

This handbook is a work in progress. Planned topics do not represent completed study.
