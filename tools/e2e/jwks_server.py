import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, "/home/user/webapp/tests")
from jwt_helpers import jwks
DOC = json.dumps(jwks()).encode()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(DOC)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8799), H).serve_forever()
