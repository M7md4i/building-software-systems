# Lab 01 — HTTP and Concurrency

Status: ready for practice; results not recorded.

## Goal

Observe how a sequential server differs from a threaded server when several I/O-like requests arrive together.

## Setup

Python 3, two terminals, no external dependencies. Bind to localhost only; this is not a production server.

From this directory:

```bash
python server.py
```

In a second terminal:

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/unknown
python client.py
```

Stop the server with Ctrl+C, restart with `python server.py --threaded`, then run `python client.py` again.

## Expected behavior

Five concurrent requests to /slow (each sleeps one second) take approximately five seconds in sequential mode and one second in threaded mode. Actual timings depend on environment and scheduling. Sleep simulates waiting, not CPU-intensive work.

## Record your results

| Mode | Total elapsed | Notes |
| --- | --- | --- |
| Sequential | Pending | |
| Threaded | Pending | |

Record Python version, OS, number of requests, and at least three runs. Explain why threading helps this workload and what might happen under CPU-intensive work.

Related: [Client–server architecture](../../notes/fundamentals/client-server-architecture.md).
