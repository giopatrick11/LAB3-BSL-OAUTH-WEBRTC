# Lab 3 completion report — SyncMeet

**Group:** APCIDA  
**Date:** 6 December 2026  
**Status:** User screenshots confirm BSL v1.3.4, a public login page, and GitHub sign in in Codespaces. Docker with a Cloudflare Quick Tunnel now supports two signed-in participants and chat. Remote camera and microphone did not work in the two-user test. Google sign in and the full-group demo remain pending.

## Requirement status

| Requirement | Status | Evidence / remaining action |
| --- | --- | --- |
| Official starter and attribution | COMPLETE | `app.bzg`, `public/index.html`, manifest, `.gitattributes`, and original MIT `LICENSE` retained and adapted. |
| Safe config and certificate exclusion | COMPLETE | `.gitignore` and `config.example.bzg` added; ignore rules checked. No starter `config.bzg` or Git history copied. |
| BSL backend architecture | COMPLETE in source; runtime unverified | OAuth, sessions, signaling, and chat remain in `app.bzg`. Added configurable port/TLS for a hosting proxy. |
| BSL v1.3.4 installation | COMPLETE in Codespaces | User screenshot showed interpreter v1.3.4 on Linux; unavailable on this Mac. |
| Google and GitHub OAuth | PARTIAL | GitHub sign in succeeded in Codespaces and local Docker by user report. Google sign in and error handling remain untested. |
| Local HTTPS | COMPLETE for startup | The local Docker HTTPS endpoint returned HTTP 200 and the user signed in through the local page. |
| Shared Codespaces HTTPS/WSS | PARTIAL | Public HTTPS page and GitHub callback worked. WSS signaling still disconnected on Join Call after the Host-checked proxy Origin fix was deployed; inspect the BSL server log. |
| Docker alternative | PARTIAL | The Ubuntu 24.04 image built with BSL v1.3.4, local HTTPS returned HTTP 200, and the user reported GitHub sign in and Join Call working. Through a public tunnel, two users joined and exchanged chat messages, but remote media did not work. |
| Cloudflare Quick Tunnel | PARTIAL | Public HTTPS, GitHub sign in, two-user signaling, and chat work by user screenshots. BSL rejected Cloudflare's `Sec-Websocket-Key` capitalization before signaling; a local Nginx proxy now forwards the expected spelling. Remote camera and microphone failed in the two-user test. |
| Login UI redesign | COMPLETE on desktop; mobile test pending | User screenshot showed branded login page. |
| Video calling and chat redesign | COMPLETE in source; live test pending | Responsive grid, local preview, avatars/fallbacks, controls, count/status, drawer, chat bubbles. |
| Full group video call | BLOCKED | Requires three members, provider logins, cameras/mics, and a shared live server. |
| README and guides | PARTIAL | Written with explicit missing outputs, usernames, contributions, screenshots, and video URL. |
| GitHub group repository and MOLE submission | PARTIAL | The group repository and two commits exist on GitHub. MOLE submission and final evidence remain pending. |

## Files created or modified

- `app.bzg`: preserved BSL starter and added configurable TLS/port plus null checks.
- `public/index.html`: complete SyncMeet UI redesign and client behavior integration.
- `package.json`: SyncMeet metadata; fixed JSON syntax.
- `.gitattributes`, `LICENSE`: copied from starter without license edits.
- `.gitignore`, `config.example.bzg`: safe configuration.
- `.devcontainer/devcontainer.json`, `.devcontainer/install-bsl.sh`: Linux Codespaces setup.
- `Dockerfile`, `compose.yaml`, `.dockerignore`, `docker/nginx.conf`, `docs/DOCKER_GUIDE.md`: local Linux container and WebSocket proxy option.
- `README.md`, `LAB_COMPLETION_REPORT.md`, `docs/`: lab documentation, test report, evidence directories.
- `references/`: local manuals remain ignored and were not moved into application source.

## Security verification

`git check-ignore -v` confirmed `config.bzg`, `cert/key.pem`, `.env.local`, and `references/` are ignored. An initial scan of 21 project files found no private-key, GitHub-token, or Google-API-key patterns; that limited scan cannot prove that every possible secret is absent. This repository started with a fresh history and now has two commits on its GitHub remote; the starter's Git history was not imported. No real credentials were copied into tracked files or printed. The instructor's upstream starter currently tracks a `config.bzg` with non-placeholder credential-like values. The owner should verify whether they are live and rotate them if so. Never merge that upstream Git history or config into the group repository. If a real secret is ever committed to the group repository, rotate it immediately and coordinate secure history remediation before publishing.

## Actual verification

JavaScript syntax, JSON syntax, static DOM IDs/routes, and ignore rules passed locally. User screenshots show a successful BSL v1.3.4 check, rendered desktop UI, and GitHub sign in in Codespaces. A Codespaces Join Call attempt still showed `Signaling disconnected` after the revised `app.bzg` was deployed. Local BSL commands returned `command not found`. The Docker image built, its HTTPS endpoint returned HTTP 200, and user screenshots showed a two-person public room and exchanged chat messages. Remote audio/video failed in that test. See [test report](docs/TEST_REPORT.md) for every PASS, FAIL, BLOCKED, and NOT TESTED result.

## Exact next commands

In a Linux x86_64 Codespace opened from the group's repository:

```bash
bonezegei --version
cp config.example.bzg config.bzg
# Edit config.bzg privately: public HTTPS origin, callback URLs, OAuth credentials,
# serverPort = 3000, useTls = false.
bzg install
bzg run
```

For local HTTPS on a supported environment, use the certificate commands in [setup guide](docs/SETUP_GUIDE.md), then `bzg install` and `bzg run`. Do not run `bzg install` until the runtime reports v1.3.4.

## Manual group actions and missing evidence

1. Use the existing group GitHub repository without importing upstream `config.bzg` or history. Assign each member their own real branch/PR work. Fill GitHub usernames and actual contribution descriptions from the resulting commits.
2. In private provider consoles, create Google and GitHub OAuth apps and put credentials into ignored `config.bzg`. Register exact callbacks for the shared HTTPS URL.
3. Confirm BSL v1.3.4, install dependencies, start the server, and test both providers, logout, WSS, devices, chat, and a three-person call from separate devices. Investigate TURN if media fails across networks.
4. Add **genuine** version/install/server logs and the ten screenshot files listed in [submission checklist](docs/SUBMISSION_CHECKLIST.md). README currently has no real logs or screenshots.
5. Record the full-group live demo using [demo script](docs/DEMO_SCRIPT.md), upload it with viewable link permissions, and add the final URL to README.
6. If the group repository is private, add instructor `jofelbatutay` as a collaborator. Submit the repository URL and recording URL on MOLE before the deadline.

## Publication state

The initial project, Codespaces signaling fix, and Docker option are in the GitHub repository. Suggested branches, commit subjects, and assignments are in [group contributions](docs/GROUP_CONTRIBUTIONS.md). A private repository should include the instructor collaborator before MOLE submission.
