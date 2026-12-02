"""Local educational HTTP server, not for production."""
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status = 200
        if self.path == "/health":
            payload = {"status": "ok"}
        elif self.path == "/users/42":
            payload = {"id": 42, "name": "Demo User"}
        elif self.path == "/slow":
            time.sleep(1)
            payload = {"message": "done"}
        else:
            status = 404
            payload = {"error": "not found"}
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--threaded", action="store_true")
    args = parser.parse_args()
    server_class = ThreadingHTTPServer if args.threaded else HTTPServer
    with server_class(("127.0.0.1", 8080), Handler) as server:
        print("Listening on http://127.0.0.1:8080", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
