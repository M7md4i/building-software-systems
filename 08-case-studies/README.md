# 08 — Real-World Case Studies

Study existing production systems using public engineering articles, papers or open-source code. Reconstruct a selected subsystem at a realistic local scale, run experiments, and explain trade-offs. These are independent educational implementations, not original company code or exact replicas.

## Workflow

1. Select a real system and cite original public sources.
2. Identify its problem, constraints, architecture and bottlenecks.
3. Distinguish documented facts from assumptions and unknowns.
4. Design a reduced implementation with explicit scope.
5. Implement it, add tests, and run reproducible load and failure experiments.
6. Record measured results, limitations, and lessons learned.

## Case structure

```text
08-case-studies/
└── NN-system-name/
    ├── README.md
    ├── analysis.md
    ├── architecture.md
    ├── implementation/
    ├── experiments/
    └── results.md
```

Create folders as content is developed. Use the [case study template](../templates/case-study.md). Cross-link relevant domain notes.

## Case backlog

| Case | Focus | Status |
| --- | --- | --- |
| [Discord message storage](44-discord-message-storage/README.md) | Partitioning, hot partitions, request coalescing and message reads | Planned |
| Stripe-inspired payment API | Idempotency and safe retries | Planned; source selection pending |
| Uber-inspired dispatch | Geospatial matching and real-time events | Planned; source selection pending |
| Netflix-inspired streaming | Content delivery and resilience | Planned; source selection pending |
| AI retrieval system | Retrieval, inference latency and evaluation | Planned; real system and source selection pending |

Original design exercises without a real-system source belong in [end-to-end-systems](../07-end-to-end-systems/README.md).

## Ordered topics

| Order | Topic | Practical outcome |
| --- | --- | --- |
| 44 | [44 — Discord Message Storage](44-discord-message-storage/README.md) | Build reduced storage prototype; compare partitioning/coalescing and record results |

Follow the [roadmap](../ROADMAP.md) and [progress](../PROGRESS.md).
