# 01.1 — Client–Server Fundamentals

Status: study materials prepared; learner completion pending.

## Learning outcomes

Explain client/server roles, hosts and processes, sockets, TCP endpoints, connections versus requests, message framing, trust boundaries and basic trade-offs. Implement and inspect a local TCP request/response interaction.

## Motivation and roles

A client requests a service; a server provides a service. Roles depend on the interaction, not on the device or programming language. A backend is a server to a browser and a client to a database. A server process can run on a laptop, VM or container. Multiple processes may listen on different ports on one host.

```mermaid
flowchart LR
    C[Client] -->|Request| S[Application server]
    S -->|Response| C
    S -->|Query| D[(Database server)]
    D -->|Result| S
```

A host is a device or execution environment; a process is a running program. IP addresses support network addressing; ports identify transport endpoints in context. A TCP connection is identified by its local and remote IP addresses and ports within the relevant network context.

## Socket lifecycle

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    Note over S: socket, bind, listen, accept
    C->>S: connect
    Note over S: accept returns connected socket
    C->>S: PING plus newline
    S-->>C: PONG plus newline
    Note over C,S: close connection
```

The listening socket remains available for accepting other connections. The connected socket exchanges bytes with a particular peer. A listening backlog is not a maximum number of simultaneous clients. A sequential server may handle only one accepted connection at a time despite other connection attempts being queued.

## Connection versus request

A connection is a communication channel; a request is an application-level message. Persistent connections can carry multiple requests. The lab intentionally supports only one request per connection. TCP transports a reliable ordered byte stream, not application messages; a single recv call may return partial or combined messages. Application framing can use delimiters, length prefixes or protocol-specific rules. Our protocol uses a newline delimiter and limits each line to 1024 bytes including its delimiter.

## Trust boundary

Clients can be modified and requests forged. Client validation improves usability but does not replace server-side validation, authentication or authorization. Centralized service ownership does not require a single physical machine.

## Trade-offs

| Choice | Benefit | Limitation |
| --- | --- | --- |
| Local processing | Low network dependence, offline operation | Harder to share authoritative state |
| Server-side processing | Central policy, shared state | Network latency and service dependency |
| Connection per request | Simple lifecycle | Repeated connection setup |
| Persistent connections | Reuse and lower setup overhead | Connection lifecycle, limits and idle cleanup |
| Sequential handling | Easy to understand | Slow client can block later work |
| Concurrent handling | Better overlap for waiting workloads | Resource management and synchronization |

## Failure scenarios

A client can fail to connect if no service is listening; a connection may time out or close before a complete response. A successful send does not prove that the application processed the request. An application error response is distinct from a transport failure. Timeouts require careful handling, especially for operations that modify state.

## Practice and assessment

- [TCP request/response lab](../labs/tcp-request-response/README.md)
- [Lesson self-check](../assessments/01-client-server-fundamentals.md)
- [Topic overview](../README.md)

## Further reading

- [Python socket programming HOWTO](https://docs.python.org/3/howto/sockets.html)
- [Python socket reference](https://docs.python.org/3/library/socket.html)
- [MDN client-server overview](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-Server_overview)
