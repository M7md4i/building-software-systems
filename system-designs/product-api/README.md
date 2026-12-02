# Product API — Design Exercise

Status: unsolved exercise.

## Requirements

- 100,000 daily active users; 20 requests per user per day.
- 95% reads, 5% writes; peak traffic is 10× average.
- Average response: 5 KB; tested app instance capacity assumption: 100 RPS.
- Availability target: 99.9%.

## Tasks

Estimate average and peak RPS, read/write load and bandwidth. Size the application tier with headroom and one-instance failure tolerance. Draw the high-level design; justify whether a load balancer and cache are appropriate. Explain behavior during database failure and how to measure availability.

## Your design

Add assumptions, API contracts, data model, diagram, calculations, alternatives, failure modes, and open questions. Do not treat an availability target as a proven result.

Related: [Client–server architecture](../../notes/fundamentals/client-server-architecture.md).
