"""Internal TURN credential issuer. Nginx exposes it only after BSL session auth."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

STUN_ONLY = {"iceServers": [{"urls": "stun:stun.l.google.com:19302"}], "turnConfigured": False}
API = "https://rtc.live.cloudflare.com/v1/turn/keys/{}/credentials/generate-ice-servers"


def get_ice_servers(key_id, key_secret):
    if not key_id and not key_secret:
        return STUN_ONLY
    if not key_id or not key_secret:
        raise ValueError("Both Cloudflare TURN key fields are required")
    if not all(char.isalnum() or char in "-_" for char in key_id):
        raise ValueError("Invalid Cloudflare TURN key ID")
    request = Request(
        API.format(key_id),
        data=b'{"ttl":7200}',
        headers={
            "Authorization": "Bearer " + key_secret,
            "Content-Type": "application/json",
            "User-Agent": "SyncMeet-Lab3-TURN/1.0",
        },
        method="POST",
    )
    with urlopen(request, timeout=8) as response:
        payload = json.loads(response.read(16384))
    servers = payload.get("iceServers")
    if not isinstance(servers, list) or not any(
        isinstance(item, dict)
        and isinstance(item.get("urls"), list)
        and any(isinstance(url, str) and url.startswith(("turn:", "turns:")) for url in item["urls"])
        and isinstance(item.get("username"), str)
        and isinstance(item.get("credential"), str)
        for item in servers
    ):
        raise ValueError("Cloudflare returned no usable TURN credentials")
    return {"iceServers": servers, "turnConfigured": True}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/ice":
            self.send_error(404)
            return
        try:
            result = get_ice_servers(
                os.environ.get("TURN_KEY_ID", ""),
                os.environ.get("TURN_KEY_API_TOKEN", ""),
            )
            body = json.dumps(result).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except HTTPError as error:
            print(f"Cloudflare TURN request failed with HTTP {error.code}.", flush=True)
            self.send_error(502, "TURN credentials unavailable")
        except (URLError, TimeoutError, ValueError, json.JSONDecodeError):
            # The public response and logs never include the TURN key or credentials.
            self.send_error(502, "TURN credentials unavailable")

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8765), Handler).serve_forever()
