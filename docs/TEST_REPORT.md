# Test report

Initially prepared on macOS (Darwin) on 6 December 2026, then updated from the user's Codespaces screenshots. **PASS** means an actual check completed or the user supplied a screenshot showing it. **FAIL** means a reproduced failure. **BLOCKED** requires missing credentials or participants. **NOT TESTED** means no end-to-end check was performed. No success is inferred from source inspection.

| Check | Result | Evidence / next check |
| --- | --- | --- |
| JavaScript syntax | PASS | Extracted inline script; `node --check` exited 0. |
| Project JSON syntax | PASS | `python3 -m json.tool` accepted `package.json` and `.devcontainer/devcontainer.json`. |
| Required DOM IDs and provider routes | PASS | Static HTML scan found required IDs and `/login/google`, `/login/github` links. This does not prove rendering. |
| Sensitive file ignore rules | PASS | `git check-ignore -v` matched `config.bzg`, `cert/key.pem`, `.env.local`, and `references/`. |
| Project credential-pattern scan | PASS | Scanned 21 project files; no private-key, GitHub token, or Google API-key patterns matched. This cannot prove the absence of every possible secret. |
| Fresh project Git history | PASS | `git log --all` returned no commits; starter `.git` was not imported. |
| BSL v1.3.4 installation | PASS in Codespaces | User screenshot showed `Bonezegei Script Interpreter v1.3.4` on Linux; the macOS command remains unavailable. |
| Local Linux container | BLOCKED | Docker client was present, but no Docker daemon socket was available. |
| `bzg install` | NOT TESTED | Codespaces installation output was not supplied. Save genuine terminal evidence. |
| `bzg run` / public page | PASS in Codespaces | User screenshot showed SyncMeet served at the public forwarded HTTPS URL. Server terminal output was not supplied. |
| Login page visual rendering | PASS on desktop | User screenshot showed the rendered SyncMeet login page. Mobile layout remains untested. |
| Google OAuth login and error handling | BLOCKED | Requires private Google credentials and a test user. |
| GitHub OAuth login | PASS in Codespaces | User reported successful login and showed the meeting room with their GitHub identity. Error handling remains untested. |
| Authenticated `/api/me` | PASS in Codespaces | Meeting room displayed the authenticated GitHub identity after login. |
| Logout and session expiry | BLOCKED | Requires real session and BSL server. |
| Camera and microphone permissions | BLOCKED | Requires browser on secure running server. |
| Join/leave call and media toggles | BLOCKED | Requires BSL, browser, devices, and real OAuth. |
| WebSocket `/signal` | FAIL in current Codespaces checkout | User screenshot after Join Call showed `Signaling disconnected`. Codespaces is known to rewrite `Origin` to an internal URL; a narrow Host-checked exception was added to the local `app.bzg`, but has not been deployed or retested. |
| WebRTC negotiation | BLOCKED | Requires a working signaling connection and two browsers. |
| Multi-user video / participant disconnect | BLOCKED | Requires all three group members on the same live URL. |
| Real-time chat | BLOCKED | Requires live authenticated signaling connections. |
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
```

The extracted JavaScript file lived in temporary storage and was not added to the repository. Do not present this table as proof that the live app works. Add genuine runtime outputs and screenshots after the group performs the checks.
