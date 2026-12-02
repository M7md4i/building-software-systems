# Discord Message Storage

Status: planned case study; implementation and measurements pending.

## Primary source

- [How Discord Stores Trillions of Messages](https://discord.com/blog/how-discord-stores-trillions-of-messages?curius=1959) — Discord Engineering, Bo Ingram, March 6, 2023.

## Study scope

Analyze the reported message storage architecture and the Cassandra-to-ScyllaDB migration. Focus on channel/time-bucket partitioning, hot partitions, concurrent reads and tail latency. Do not assume access to Discord's private code or infrastructure.

## Proposed local reconstruction

Build a small message storage API with synthetic message data. Compare an initial schema with a channel/time-bucket schema and compare concurrent reads with and without request coalescing. Choose database and language after studying the source and specifying experimental controls. The local prototype is inspired by the published design, not a replica of Discord production.

## Planned artifacts

- analysis.md — source-backed analysis, assumptions, trade-offs and unknowns.
- architecture.md — local architecture, schema and API design.
- implementation/ — runnable code and tests.
- experiments/ — workload generator, reproducible commands, hot-channel and failure scenarios.
- results.md — actual throughput, p50/p95/p99 latency, errors and limitations.

No benchmark results or implementation are claimed yet.

## Related topics

- [Databases](../../foundations/databases/README.md)
- [Partitioning](../../distributed-systems/partitioning/README.md)
- [Performance](../../production-engineering/performance/README.md)
