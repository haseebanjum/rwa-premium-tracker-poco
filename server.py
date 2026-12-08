"""Tiny proxy for the RWA Premium Tracker.

Serves index.html and proxies CoinMarketCap RWA endpoints so the API key
never appears in the repo or in the browser.

Usage:
    export CMC_API_KEY="your-key-here"
    python3 server.py
    # open http://localhost:8000

Endpoints:
    GET /api/rwa/quotes?symbol=NVDA,GOLD
        -> GET https://pro-api.coinmarketcap.com/v5/real-world-assets/quotes/latest
    GET /api/rwa/list?asset_type=stock
        -> GET https://pro-api.coinmarketcap.com/v5/real-world-assets/assets/list
"""

import json
import os
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

CMC_BASE = "https://pro-api.coinmarketcap.com"
API_KEY = os.environ.get("CMC_API_KEY", "")


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/rwa/quotes":
            self._proxy("/v5/real-world-assets/quotes/latest", parsed.query)
        elif parsed.path == "/api/rwa/list":
            self._proxy("/v5/real-world-assets/assets/list", parsed.query)
        else:
            super().do_GET()

    def _proxy(self, path, query):
        if not API_KEY:
            self._json(500, {"error": "CMC_API_KEY is not set on the server"})
            return
        url = f"{CMC_BASE}{path}?{query}" if query else f"{CMC_BASE}{path}"
        req = urllib.request.Request(
            url, headers={"X-CMC_PRO_API_KEY": API_KEY, "Accept": "application/json"}
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                body = resp.read()
        except urllib.error.HTTPError as e:
            self._json(e.code, {"error": e.read().decode("utf-8", "replace")})
            return
        except Exception as e:  # noqa: BLE001 - surface as JSON for the demo
            self._json(502, {"error": str(e)})
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"RWA Premium Tracker on http://localhost:{port} (live API: {'on' if API_KEY else 'OFF - set CMC_API_KEY'})")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
