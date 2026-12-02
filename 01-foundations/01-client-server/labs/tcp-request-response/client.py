"""Send one command and read a newline-delimited response."""
import socket
import sys

HOST, PORT = "127.0.0.1", 9090


def request(command):
    with socket.create_connection((HOST, PORT), timeout=5) as conn:
        conn.sendall((command + "\n").encode("utf-8"))
        with conn.makefile("rb") as reader:
            line = reader.readline(1025)
        if not line.endswith(b"\n") or len(line) > 1024:
            raise RuntimeError("Incomplete or oversized response")
        return line[:-1].decode("utf-8")


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else "PING"
    print(request(command))
