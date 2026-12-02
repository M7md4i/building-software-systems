# Lab 01.1 — TCP Request and Response

Status: starter code prepared and smoke-tested in the authoring environment; learner execution pending.

## Goal

Observe socket creation, listening, connection establishment, application-level framing, responses and connection failure without an HTTP framework.

## Run

Requires Python 3; no external packages. In this directory, open two terminals.

Terminal 1:
```bash
python server.py
```
Terminal 2:
```bash
python client.py PING
python client.py HELLO
```

Expected: PONG and ERROR unknown command. Stop server with Ctrl+C, then rerun the client and inspect the exception. Restart the server before other tests.

## Exercises

1. Observe the accepted peer IP and port printed by the server for each connection.
2. Explain why different client ports can target the same server port.
3. Add a TIME command (return UTC timestamp); reject unknown commands as before.
4. While one client waits without a newline, start a second client. Explain the behavior of the sequential server. Keep all traffic on localhost.
5. Explain why a delimiter, a read limit and a timeout are useful. The timeout is a per-socket-operation timeout, not a complete request deadline.

## Limitations

One newline-delimited request per connection. Sequential processing, no authentication, TLS, concurrency or production-grade resource controls. The listen backlog does not cap total connections. This code is educational and binds only to loopback.

## Evidence

- [Results worksheet](results.md)
- [Lesson notes](../../notes/01-client-server-fundamentals.md)
- [Assessment](../../assessments/01-client-server-fundamentals.md)
