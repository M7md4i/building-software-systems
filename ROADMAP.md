# System Design Handbook — Learning Roadmap

Start at topic 01. Each topic has its own study checklist, practical deliverable and previous/next navigation. The earlier 24-week core plan is a pacing guide, not a deadline. AI, data engineering and full project/case-study work extend it; at about 12 hours per week, allow roughly 36–48 weeks or longer for the full curriculum.

## Study routine

Read → write notes → draw diagrams → run a focused lab → compare trade-offs and failures → self-test → record evidence. Aim for 2 hours/day, six days/week, adjusting to the topic. Use the [templates](templates/README.md) and [progress tracker](PROGRESS.md).

## Phase 01 — [Foundations](01-foundations/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 01 | [01 — Client Server](01-foundations/01-client-server/README.md) | Roles, request lifecycle, tiers, state and scaling | Run HTTP/concurrency lab; solve product API capacity exercise |
| 02 | [02 — Networking](01-foundations/02-networking/README.md) | DNS → TCP/UDP → HTTP/HTTPS → TLS → proxies and WebSockets | Inspect DNS and HTTP; measure connection timings with curl |
| 03 | [03 — Operating Systems](01-foundations/03-operating-systems/README.md) | Processes, threads, scheduling, memory and sockets | Compare processes and threads; observe resource usage |
| 04 | [04 — Concurrency](01-foundations/04-concurrency/README.md) | Races, locks, async I/O, parallelism and worker pools | Reproduce a race and compare concurrent workloads |
| 05 | [05 — API Design](01-foundations/05-api-design/README.md) | REST, contracts, validation, pagination, idempotency and gRPC | Build a paginated API with validation and contract tests |
| 06 | [06 — Databases](01-foundations/06-databases/README.md) | Data modeling, ACID, isolation, indexes and storage engines | Compare indexed/unindexed queries and transaction isolation |
| 07 | [07 — Caching](01-foundations/07-caching/README.md) | Cache-aside, TTL, eviction, invalidation, hot keys and stampedes | Implement LRU cache and measure hit/miss behavior |
| 08 | [08 — Messaging](01-foundations/08-messaging/README.md) | Queues, pub/sub, delivery guarantees, ordering and backpressure | Build producer/consumer demo with retries and deduplication |
| 09 | [09 — Scalability](01-foundations/09-scalability/README.md) | Capacity, load balancing, CDN, rate limiting and bottlenecks | Load test multiple instances and estimate peak capacity |

## Phase 02 — [Distributed Systems](02-distributed-systems/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 10 | [10 — Consistency](02-distributed-systems/10-consistency/README.md) | Consistency models, CAP and PACELC | Demonstrate stale reads and discuss network partitions |
| 11 | [11 — Replication](02-distributed-systems/11-replication/README.md) | Leader/follower, multi-leader and leaderless replication | Observe replication lag and failover |
| 12 | [12 — Partitioning](02-distributed-systems/12-partitioning/README.md) | Sharding, consistent hashing, skew and rebalancing | Simulate hash/range partitioning and hot partitions |
| 13 | [13 — Consensus](02-distributed-systems/13-consensus/README.md) | Quorums, leader election, Raft and Paxos | Simulate quorum decisions and leader loss |
| 14 | [14 — Distributed Transactions](02-distributed-systems/14-distributed-transactions/README.md) | 2PC, distributed locks, clocks and transaction boundaries | Compare coordination and compensating actions |
| 15 | [15 — Fault Tolerance](02-distributed-systems/15-fault-tolerance/README.md) | Partial failure, timeouts, retries and recovery | Inject service failures and record recovery behavior |

## Phase 03 — [Software Architecture](03-software-architecture/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 16 | [16 — Modular Monolith](03-software-architecture/16-modular-monolith/README.md) | Modules, boundaries, coupling and cohesion | Build a modular service and document its boundaries |
| 17 | [17 — Domain Driven Design](03-software-architecture/17-domain-driven-design/README.md) | Bounded contexts, aggregates, invariants and domain events | Model an order/inventory domain and write an ADR |
| 18 | [18 — Microservices](03-software-architecture/18-microservices/README.md) | Service boundaries, communication and deployment trade-offs | Extract one service and compare with the monolith |
| 19 | [19 — Event Driven Architecture](03-software-architecture/19-event-driven-architecture/README.md) | Events, CQRS, event sourcing, saga and outbox | Build an event flow with transactional outbox |

## Phase 04 — [Production Engineering](04-production-engineering/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 20 | [20 — Observability](04-production-engineering/20-observability/README.md) | Metrics, logs, traces, SLIs and alerting | Instrument a service and trace a failed request |
| 21 | [21 — Reliability](04-production-engineering/21-reliability/README.md) | SLOs, error budgets, resilience, backups and recovery | Define an SLO and test retries and recovery |
| 22 | [22 — Performance](04-production-engineering/22-performance/README.md) | Latency percentiles, throughput, profiling and bottlenecks | Load test and record p50/p95/p99 and errors |
| 23 | [23 — Security](04-production-engineering/23-security/README.md) | Authentication, authorization, secrets and threat modeling | Threat-model an API and test access boundaries |
| 24 | [24 — Testing](04-production-engineering/24-testing/README.md) | Unit, integration, contract, load and failure testing | Build a service test suite |
| 25 | [25 — Infrastructure](04-production-engineering/25-infrastructure/README.md) | Containers, CI/CD, deployments, orchestration and cost | Package a service and automate checks |

## Phase 05 — [Data Engineering](05-data-engineering/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 26 | [26 — Data Pipelines](05-data-engineering/26-data-pipelines/README.md) | ETL/ELT, orchestration, idempotence and data quality | Build a repeatable batch pipeline with validation |
| 27 | [27 — Data Platforms](05-data-engineering/27-data-platforms/README.md) | Warehouses, lakes, lakehouses and governance | Compare storage/query layouts on a sample dataset |
| 28 | [28 — Stream Processing](05-data-engineering/28-stream-processing/README.md) | Event time, windows, state and delivery semantics | Build windowed aggregation with late-event handling |

## Phase 06 — [AI System Design](06-ai-system-design/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 29 | [29 — ML System Design](06-ai-system-design/29-ml-system-design/README.md) | Training/serving boundaries, features and feedback | Design a model-serving pipeline and document contracts |
| 30 | [30 — LLM Architecture](06-ai-system-design/30-llm-architecture/README.md) | Model gateways, context, token budgets and orchestration | Build a model gateway with request limits and cost tracking |
| 31 | [31 — Vector Databases](06-ai-system-design/31-vector-databases/README.md) | Embeddings, nearest-neighbor retrieval, indexes and filtering | Compare exact and approximate retrieval |
| 32 | [32 — RAG](06-ai-system-design/32-rag/README.md) | Chunking, indexing, retrieval, reranking, grounding and citations | Build RAG prototype and evaluate retrieval and answers |
| 33 | [33 — Inference Serving](06-ai-system-design/33-inference-serving/README.md) | Batching, caching, concurrency, latency and cost | Benchmark a small local model or simulated endpoint |
| 34 | [34 — Model Evaluation](06-ai-system-design/34-model-evaluation/README.md) | Offline/online evaluation, quality and regression tests | Create an evaluation set and compare configurations |
| 35 | [35 — AI Agents](06-ai-system-design/35-ai-agents/README.md) | Tool use, state, permissions, planning and human review | Build a constrained tool-using agent and test failures |
| 36 | [36 — MLOps LLMOps](06-ai-system-design/36-mlops-llmops/README.md) | Versioning, deployment, monitoring, drift and rollback | Version a model pipeline and test rollback |

## Phase 07 — [End-to-End Systems](07-end-to-end-systems/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 37 | [37 — Url Shortener](07-end-to-end-systems/37-url-shortener/README.md) | Requirements, key generation, redirects and caching | Design and implement URL shortening with tests |
| 38 | [38 — Distributed Key Value Store](07-end-to-end-systems/38-distributed-key-value-store/README.md) | Partitioning, replication, consistency and recovery | Implement a reduced KV store and test node failures |
| 39 | [39 — E Commerce](07-end-to-end-systems/39-e-commerce/README.md) | Catalog, inventory, orders and workflows | Build order/inventory flow with documented invariants |
| 40 | [40 — Payment System](07-end-to-end-systems/40-payment-system/README.md) | Idempotency, ledger, reconciliation and failures | Simulate payments and test duplicate requests |
| 41 | [41 — Real Time Messaging](07-end-to-end-systems/41-real-time-messaging/README.md) | Connections, delivery, presence and fan-out | Build messaging prototype with reconnect and deduplication |
| 42 | [42 — Search System](07-end-to-end-systems/42-search-system/README.md) | Ingestion, indexing, ranking and retrieval | Build searchable index and measure retrieval |
| 43 | [43 — Video Streaming](07-end-to-end-systems/43-video-streaming/README.md) | Media ingestion, storage, delivery and playback | Prototype a small media-delivery pipeline |

## Phase 08 — [Real-World Case Studies](08-case-studies/README.md)

| # | Topic | Study | Deliverable |
| --- | --- | --- | --- |
| 44 | [44 — Discord Message Storage](08-case-studies/44-discord-message-storage/README.md) | Study published Discord storage design; separate facts from assumptions | Build reduced storage prototype; compare partitioning/coalescing and record results |

## Start now — first sessions

1. Topic 01: client-server notes, HTTP server, concurrency benchmark and product API design exercise.
2. Topic 02: DNS, TCP/UDP, HTTP/HTTPS, TLS, proxies and WebSockets. Study in separate sessions.
3. Topics 03 and 04: operating systems and concurrency. Revisit the first lab to explain its results.

## Milestones

- After 09: build a small REST API or URL shortener; measure capacity and cache behavior.
- After 15: prototype a partitioned key-value store with failure tests.
- After 19: design an e-commerce workflow and document decisions.
- After 25: instrument and load test a backend; verify recovery and access controls.
- After 28: build a batch/stream pipeline.
- After 36: build and evaluate a constrained RAG or AI-serving prototype.
- Topics 37–43: expand end-to-end projects; reuse previous prototypes rather than duplicate.
- Topic 44: source-backed real-world study, local implementation and measured results. Continue the case-study backlog as new topics are chosen.

## Completion criteria

Explain the concept without notes, justify alternatives, finish the practical work or document blockers, and record evidence (code, diagrams, tests or results). Mark complete only when reviewed. Never invent measurements.
