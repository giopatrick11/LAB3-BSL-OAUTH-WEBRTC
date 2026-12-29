# Test report

Initially prepared on macOS (Darwin) on 6 December 2026, then updated from the user's Codespaces screenshots. **PASS** means an actual check completed or the user supplied a screenshot showing it. **FAIL** means a reproduced failure. **BLOCKED** requires missing credentials or participants. **NOT TESTED** means no end-to-end check was performed. No success is inferred from source inspection.

| Check | Result | Evidence / next check |
| --- | --- | --- |
| JavaScript syntax | PASS | Extracted inline script; `node --check` exited 0. |
| Project JSON syntax | PASS | `python3 -m json.tool` accepted `package.json` and `.devcontainer/devcontainer.json`. |
| Required DOM IDs and provider routes | PASS | Static HTML scan found required IDs and `/login/google`, `/login/github` links. This does not prove rendering. |
| Sensitive file ignore rules | PASS | `git check-ignore -v` matched `config.bzg`, `cert/key.pem`, `.env.local`, and `references/`. |
| Project credential-pattern scan | PASS | Scanned 21 project files; no private-key, GitHub token, or Google API-key patterns matched. This cannot prove the absence of every possible secret. |
| Fresh project Git history | PASS | Project began without the starter `.git`; it now has its own commits and GitHub remote. |
| BSL v1.3.4 installation | PASS in Codespaces | User screenshot showed `Bonezegei Script Interpreter v1.3.4` on Linux; the macOS command remains unavailable. |
| Local Linux container | PASS (startup) | Docker Desktop ran the BSL and Nginx containers, and `docker compose ps` showed `127.0.0.1:8443` mapped to the proxy's port 443. |
| Docker build and HTTPS response | PASS | Ubuntu 24.04 image built with BSL v1.3.4 and installed the `http` package. `curl -k https://localhost:8443` returned HTTP 200. The user later reported local GitHub sign in and Join Call success. |
| Cloudflare Quick Tunnel | PASS for public page, GitHub sign in, and group call by user report | The first tunnel returned HTTP 200 and GitHub sign in worked, but Join Call disconnected. BSL required exact `Sec-WebSocket-Key` capitalization, so Nginx normalizes the header. The replacement tunnel returned HTTP 200, a public WebSocket test returned 101, and user screenshots showed chat. After TURN setup, the user reported all three participants could see and hear each other. Temporary URLs were kept out of tracked files. |
| `bzg install` | PASS | Installed `http` for x86 in Docker (Ubuntu 24.04). See `docs/logs/02-dependency-installation.txt`. |
| `bzg run` / public page | PASS in Codespaces | User screenshot showed SyncMeet served at the public forwarded HTTPS URL. Server terminal output was not supplied. |
| Login page visual rendering | PASS on desktop | User screenshot showed the rendered SyncMeet login page. Mobile layout remains untested. |
| Google OAuth login and error handling | PASS | Google sign in shown in the [demo video](https://drive.google.com/file/d/13RxqtHeJxHOymaXexldQwXM_h78HLd_0/view). |
| GitHub OAuth login | PASS in Codespaces and local Docker | User reported successful sign in on both URLs. Error handling remains untested. |
| Authenticated `/api/me` | PASS in Codespaces | Meeting room displayed the authenticated GitHub identity after login. |
| Logout and session expiry | NOT TESTED | A real session and BSL server are available in Codespaces; test logout and expiry there. |
| Camera and microphone permissions | PASS for permission prompt | User reported allowing the browser permission prompt. Media quality and device toggles remain untested. |
| Join/leave call and media toggles | PASS on join through local Docker and public tunnel; FAIL in Codespaces | User reported Join Call stays connected through the replacement tunnel. A previous Codespaces attempt showed `Signaling disconnected`. Leave and toggles remain untested. |
| WebSocket `/signal` | PASS through local Docker and public tunnel; FAIL in Codespaces | The public WebSocket handshake returned 101 and the user reported a connected signed-in call. The Codespaces screenshot after the pushed Origin fix was pulled showed `Signaling disconnected`; BSL server rejection logs are still needed to identify that proxy or app difference. |
| WebRTC negotiation | PASS by user report after BSL fix and TURN | Payload-free server logs showed signal frames rejected before the fix because BSL's loose `== null` treated participant ID 0 and parsed JSON objects as null. Type-based validation was deployed locally and logs showed WebRTC frames forwarded. Cloudflare TURN supplied relay candidates; the user then reported a working three-person call. |
| Multi-user video / participant disconnect | PASS for three-person media by user report | After Cloudflare TURN was configured, the user reported all three participants could see and hear both others in the same call. Earlier STUN-only attempts failed. Disconnect behavior and a saved screenshot or recording remain untested. |
| Real-time chat | PASS with two users | User screenshot showed messages exchanged between two signed-in participants. |
| Desktop and mobile responsive layouts | NOT TESTED | Desktop login/meeting screenshots were supplied, but responsive behavior and mobile layout were not tested. |
| TURN credential integration | PASS for credential delivery and allocation | Mocked key generation tests passed. With a real TURN Server key, the internal service received temporary credentials and one TURN server entry from Cloudflare. Nginx returned HTTP 401 for an unsigned `/api/ice` request and HTTP 200 for the user's signed-in browser. A browser test with `iceTransportPolicy: "relay"` returned `true` for a relay candidate. Full three-person video, audio and chat worked in the [demo video](https://drive.google.com/file/d/13RxqtHeJxHOymaXexldQwXM_h78HLd_0/view). No key or temporary credential values were logged. |
| TURN/ICE across restrictive networks | PASS by browser test and user report | One peer had remained in ICE `checking` despite receiving an SDP answer with seven embedded candidates. After Cloudflare TURN was configured, a relay candidate was gathered in the browser and the user reported a working three-person video/audio call. Exact selected candidate pairs were not recorded. |

## Commands actually run

```text
node --check /private/tmp/syncmeet-client.js            # exit 0
python3 -m json.tool package.json                    # exit 0
python3 -m json.tool .devcontainer/devcontainer.json # exit 0
git check-ignore -v config.bzg cert/key.pem ...      # matched ignore rules
bonezegei --version                                 # command not found
bzg install                                         # command not found
bzg run                                             # command not found
docker compose build                                # passed; BSL v1.3.4 and http package installed
docker compose up -d                                # container started
curl -ksS -o /dev/null -w '%{http_code}\n' https://localhost:8443 # HTTP 200
```

The extracted JavaScript file lived in temporary storage and was not added to the repository. Do not present this table as proof that the live app works. Add genuine runtime outputs and screenshots after the group performs the checks.
