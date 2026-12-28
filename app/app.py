import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.getenv("PORT", "8080"))
VERSION = os.getenv("APP_VERSION", "dev")
ENV_NAME = os.getenv("ENV_NAME", "local")

class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/healthz":
            self._send(200, {"status": "ok"})
        elif self.path == "/readyz":
            self._send(200, {"status": "ready", "env": ENV_NAME})
        elif self.path == "/":
            self._send(200, {"service": "gitops-lab-api", "version": VERSION, "env": ENV_NAME})
        else:
            self._send(404, {"error": "not found"})

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}", flush=True)

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
