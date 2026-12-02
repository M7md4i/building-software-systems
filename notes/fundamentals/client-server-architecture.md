# Client–Server Architecture

Status: study note — review and expand in your own words.

## Concept

A client requests a service; a server provides it. These are roles, not fixed machine types. An application can be a server to a browser and a client to a database.

```mermaid
flowchart LR
    C[Client] -->|HTTP request| A[Application server]
    A -->|Query| D[(Database)]
    D -->|Result| A
    A -->|HTTP response| C
```

## Request lifecycle

For a new HTTPS connection using HTTP/1.1 or HTTP/2: DNS resolution if needed, TCP connection, TLS handshake, HTTP request, routing, authorization where required, business logic, data access and response. Cached DNS and reused connections may skip steps. HTTP/3 uses QUIC over UDP.

## Trade-offs

| Choice | Benefit | Cost / limitation |
| --- | --- | --- |
| Single instance | Simple and cheap | Single point of failure |
| Horizontal scaling | More application capacity | Load balancing, coordination, shared dependencies |
| Stateless app instances | Easier routing and replacement | State must be supplied or stored elsewhere |
| Local sessions | Simple local access | Requests may need affinity; session loss on crash |

## Performance

Latency is time per operation; throughput is completed operations per unit time. In a stable system, Little's Law gives average in-flight work L = throughput × average time in system (consistent units).

## Failure scenarios

- Timeout does not prove that an operation failed; retries need bounded policies and safe semantics.
- Scaling application instances does not remove a database bottleneck.
- Shared state stores can themselves become a point of failure.

## Practice

- [HTTP and concurrency lab](../../mini-labs/client-server/README.md)
- [Product API design exercise](../../system-designs/product-api/README.md)

## References

- [MDN: Client–Server overview](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-Server_overview)
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [System Design Primer](https://github.com/donnemartin/system-design-primer)
