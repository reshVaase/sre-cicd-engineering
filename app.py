from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json

VERSION = Path(__file__).with_name("version.txt").read_text().strip()

def response_for(path):
    if path == "/health":
        return 200, {"status": "ok", "version": VERSION}
    if path == "/":
        return 200, {"service": "Student Store", "version": VERSION, "release_note": "catalog update"}
    return 404, {"error": "not found"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, data = response_for(self.path)
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
