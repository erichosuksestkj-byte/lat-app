from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps({
                "status": "ok",
                "path": self.path
            }).encode()
        )

HTTPServer(("0.0.0.0", 3000), H).serve_forever()
