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
| Cloudflare Quick Tunnel | PASS for public page, GitHub sign in, and two-user signaling/chat | The first tunnel returned HTTP 200 and GitHub sign in worked, but Join Call disconnected. A direct test showed BSL requires exact `Sec-WebSocket-Key` capitalization while Cloudflare sends `Sec-Websocket-Key`. An Nginx proxy now normalizes the header. The replacement tunnel returned HTTP 200, a public WebSocket test returned 101, and user screenshots showed two signed-in participants and messages exchanged. Remote audio/video did not work in that test. The temporary URLs were kept out of tracked files. |
| `bzg install` | NOT TESTED | Codespaces installation output was not supplied. Save genuine terminal evidence. |
| `bzg run` / public page | PASS in Codespaces | User screenshot showed SyncMeet served at the public forwarded HTTPS URL. Server terminal output was not supplied. |
| Login page visual rendering | PASS on desktop | User screenshot showed the rendered SyncMeet login page. Mobile layout remains untested. |
| Google OAuth login and error handling | BLOCKED | Requires private Google credentials and a test user. |
| GitHub OAuth login | PASS in Codespaces and local Docker | User reported successful sign in on both URLs. Error handling remains untested. |
| Authenticated `/api/me` | PASS in Codespaces | Meeting room displayed the authenticated GitHub identity after login. |
| Logout and session expiry | NOT TESTED | A real session and BSL server are available in Codespaces; test logout and expiry there. |
| Camera and microphone permissions | PASS for permission prompt | User reported allowing the browser permission prompt. Media quality and device toggles remain untested. |
| Join/leave call and media toggles | PASS on join through local Docker and public tunnel; FAIL in Codespaces | User reported Join Call stays connected through the replacement tunnel. A previous Codespaces attempt showed `Signaling disconnected`. Leave and toggles remain untested. |
| WebSocket `/signal` | PASS through local Docker and public tunnel; FAIL in Codespaces | The public WebSocket handshake returned 101 and the user reported a connected signed-in call. The Codespaces screenshot after the pushed Origin fix was pulled showed `Signaling disconnected`; BSL server rejection logs are still needed to identify that proxy or app difference. |
| WebRTC negotiation | FAIL for two-user media | Two signed-in participants appeared in the room and chat worked, but the user reported no remote camera or microphone. The screenshots do not establish whether this is device permission, signaling data, or ICE connectivity. |
| Multi-user video / participant disconnect | FAIL for two-user media; three-user NOT TESTED | Two participants joined through the public tunnel, but remote media did not work. A three-person call and disconnect behavior remain untested. |
| Real-time chat | PASS with two users | User screenshot showed messages exchanged between two signed-in participants. |
| Desktop and mobile responsive layouts | NOT TESTED | Desktop login/meeting screenshots were supplied, but responsive behavior and mobile layout were not tested. |
| TURN/ICE across restrictive networks | NOT TESTED | Run from distinct networks; configure TURN if ICE fails. |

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
