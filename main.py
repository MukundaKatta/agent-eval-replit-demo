from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload = {
            "project": "Agent Eval Lab",
            "purpose": "Small, repeatable evaluation workflows for tool-using AI agents.",
            "links": {
                "github": "https://github.com/MukundaKatta",
                "zenodo": "https://doi.org/10.5281/zenodo.20034550",
                "orcid": "https://orcid.org/0009-0007-6071-3896",
            },
        }
        body = json.dumps(payload, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
