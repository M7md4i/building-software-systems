"""Educational TCP server: one newline-delimited request per connection."""
import socket

HOST, PORT = "127.0.0.1", 9090
LIMIT = 1024


def handle(conn):
    conn.settimeout(5)
    with conn.makefile("rb") as reader:
        line = reader.readline(LIMIT + 1)
    if not line:
        return
    if len(line) > LIMIT or not line.endswith(b"\n"):
        conn.sendall(b"ERROR invalid request\n")
        return
    try:
        request = line[:-1].decode("utf-8")
    except UnicodeDecodeError:
        conn.sendall(b"ERROR invalid UTF-8\n")
        return
    response = "PONG" if request == "PING" else "ERROR unknown command"
    conn.sendall((response + "\n").encode("utf-8"))


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Listening on {HOST}:{PORT}", flush=True)
        while True:
            conn, address = server.accept()
            with conn:
                print(f"Accepted {address}", flush=True)
                try:
                    handle(conn)
                except OSError as error:
                    print(f"Connection error: {error}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
