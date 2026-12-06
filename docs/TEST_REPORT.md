# Test report

Prepared on macOS (Darwin) on 6 December 2026. **PASS** means an actual check completed. **BLOCKED** requires a missing runtime, credentials, participants, or browser control. **NOT TESTED** means no end-to-end check was performed. No success is inferred from source inspection.

| Check | Result | Evidence / next check |
| --- | --- | --- |
| JavaScript syntax | PASS | Extracted inline script; `node --check` exited 0. |
| Project JSON syntax | PASS | `python3 -m json.tool` accepted `package.json` and `.devcontainer/devcontainer.json`. |
| Required DOM IDs and provider routes | PASS | Static HTML scan found required IDs and `/login/google`, `/login/github` links. This does not prove rendering. |
| Sensitive file ignore rules | PASS | `git check-ignore -v` matched `config.bzg`, `cert/key.pem`, `.env.local`, and `references/`. |
| Project credential-pattern scan | PASS | Scanned 21 project files; no private-key, GitHub token, or Google API-key patterns matched. This cannot prove the absence of every possible secret. |
| Fresh project Git history | PASS | `git log --all` returned no commits; starter `.git` was not imported. |
| BSL v1.3.4 installation | BLOCKED | `bonezegei --version` returned command not found on macOS. Verify on Linux/Windows. |
| Local Linux container | BLOCKED | Docker client was present, but no Docker daemon socket was available. |
| `bzg install` | BLOCKED | `bzg` command not found on macOS. Run in Codespaces after version check. |
| `bzg run` / HTTPS startup | BLOCKED | `bzg` command not found; no credentials or certificate are configured. |
| Login page visual rendering | NOT TESTED | Browser control tool was unavailable in this session. Inspect on supported runtime and capture genuine screenshot. |
| Google OAuth login and error handling | BLOCKED | Requires private Google credentials, a running server, and a test user. |
| GitHub OAuth login and error handling | BLOCKED | Requires private GitHub credentials and a running server. |
| Authenticated `/api/me` | BLOCKED | Requires real OAuth session and BSL server. |
| Logout and session expiry | BLOCKED | Requires real session and BSL server. |
| Camera and microphone permissions | BLOCKED | Requires browser on secure running server. |
| Join/leave call and media toggles | BLOCKED | Requires BSL, browser, devices, and real OAuth. |
| WebSocket `/signal` and WebRTC negotiation | BLOCKED | Requires live HTTPS/WSS server and two browsers. |
| Multi-user video / participant disconnect | BLOCKED | Requires all three group members on the same live URL. |
| Real-time chat | BLOCKED | Requires live authenticated signaling connections. |
| Desktop and mobile responsive layouts | NOT TESTED | CSS breakpoints exist; browser rendering was not available. |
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
