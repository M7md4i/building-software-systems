# System Design

A practical knowledge base and hands-on learning portfolio for designing, building, and operating software systems.

The goal is to understand **why** systems work, **when** to choose an approach, and **what happens when it fails** — not simply memorize interview solutions.

## Start here

- [Learning roadmap](ROADMAP.md) — a 24-week study plan.
- [Progress tracker](PROGRESS.md) — evidence of completed work.
- [Day 01: Client–Server Architecture](notes/fundamentals/client-server-architecture.md)
- [First mini lab: HTTP and concurrency](mini-labs/client-server/README.md)

## Repository map

| Section | Purpose |
| --- | --- |
| [notes](notes/README.md) | Concept notes organized by topic. Explain why a mechanism exists, how it works, its limits, and alternatives. |
| [mini-labs](mini-labs/README.md) | Small, isolated, reproducible experiments that demonstrate one concept. Record commands, environment, expected behavior and measured results. |
| [system-designs](system-designs/README.md) | High-level and low-level design exercises, from requirements and estimates through failure modes and trade-offs. A design need not include implementation. |
| [projects](projects/README.md) | Multi-component implementations that combine concepts. Include architecture, run instructions, tests, limitations, and decision records. |
| [case-studies](case-studies/README.md) | Real-world architecture and public incident analyses. Distinguish sourced facts, interpretation, and open questions. |
| [research-papers](research-papers/README.md) | Paper reading notes, original source links, key ideas, assumptions, limitations, and relevance. |
| [patterns](patterns/README.md) | Reusable architecture and distributed systems patterns: problem, context, solution, alternatives and consequences. |
| [cheat-sheets](cheat-sheets/README.md) | Concise reference tables, formulas, operational checklists and definitions. |
| [resources](resources/README.md) | Curated books, courses, engineering blogs, specifications and repositories. |
| [templates](templates/README.md) | Reusable Markdown templates for consistent contributions. |

## Learning workflow

1. Learn a concept and write a note in your own words.
2. Run a small lab and record actual observations.
3. Apply it to a system design, with requirements and trade-offs.
4. Combine concepts in a project; test failure scenarios.
5. Study public engineering articles and papers; cite the original sources.
6. Update progress only when you can explain or demonstrate the result.

## Conventions

- Use English technical names and lowercase kebab-case paths.
- Keep one concept per Markdown note; add diagrams close to the note or design that uses them (Mermaid is preferred).
- Cross-link related notes, labs and designs instead of duplicating content.
- Every lab/project should have a README with prerequisites and reproducible commands.
- Distinguish expected behavior from measured results. Do not claim production readiness without evidence.
- Never commit credentials, private data, or proprietary material. Link to public resources instead of copying them.
- Large standalone applications may live in separate repositories and be linked from projects.

This repository is a work in progress. Planned items are not completed work.
