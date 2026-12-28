# Lab 3 completion report — SyncMeet

**Group:** APCIDA  
**Date:** 6 December 2026  
**Status:** User screenshots confirm BSL v1.3.4, a public login page, and GitHub sign in in Codespaces. Docker with a Cloudflare Quick Tunnel and TURN now supports three-person video, audio, and chat by user report. Google sign in, saved demo evidence, and submission remain pending.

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
| Docker alternative | COMPLETE for live group test by user report | The Ubuntu 24.04 image built with BSL v1.3.4, local HTTPS returned HTTP 200, and GitHub sign in worked. Through the public tunnel and Cloudflare TURN, the user reported a three-person video/audio call and chat. Saved evidence remains pending. |
| Cloudflare Quick Tunnel | COMPLETE for live group test by user report | Public HTTPS, GitHub sign in, and chat worked by user screenshots. Nginx normalizes the WebSocket header spelling BSL expects; a type-based BSL signal guard forwards WebRTC frames; Cloudflare TURN supplies relay credentials. The user reported all three participants could see and hear each other. |
| Login UI redesign | COMPLETE on desktop; mobile test pending | User screenshot showed branded login page. |
| Video calling and chat redesign | COMPLETE in source; live test pending | Responsive grid, local preview, avatars/fallbacks, controls, count/status, drawer, chat bubbles. |
| Full group video call | COMPLETE by user report | All three members joined the public room and the user reported each could see and hear both others after Cloudflare TURN was enabled. A browser relay candidate test returned true. Record and save the final demo evidence before submission. |
| README and guides | PARTIAL | Written with explicit missing outputs, usernames, contributions, screenshots, and video URL. |
| GitHub group repository and MOLE submission | PARTIAL | The group repository and two commits exist on GitHub. MOLE submission and final evidence remain pending. |

## Files created or modified

- `app.bzg`: preserved BSL starter and added configurable TLS/port plus null checks.
- `public/index.html`: complete SyncMeet UI redesign and client behavior integration.
- `package.json`: SyncMeet metadata; fixed JSON syntax.
- `.gitattributes`, `LICENSE`: copied from starter without license edits.
- `.gitignore`, `config.example.bzg`: safe configuration.
- `.devcontainer/devcontainer.json`, `.devcontainer/install-bsl.sh`: Linux Codespaces setup.
- `Dockerfile`, `compose.yaml`, `.dockerignore`, `docker/nginx.conf`, `docker/turn_credentials.py`, `.env.example`, `docs/DOCKER_GUIDE.md`: local Linux container, WebSocket proxy, and optional Cloudflare TURN credential service.
- `README.md`, `LAB_COMPLETION_REPORT.md`, `docs/`: lab documentation, test report, evidence directories.
- `references/`: local manuals remain ignored and were not moved into application source.

## Security verification

`git check-ignore -v` confirmed `config.bzg`, `cert/key.pem`, `.env.local`, and `references/` are ignored. An initial scan of 21 project files found no private-key, GitHub-token, or Google-API-key patterns; that limited scan cannot prove that every possible secret is absent. This repository started with a fresh history and now has two commits on its GitHub remote; the starter's Git history was not imported. No real credentials were copied into tracked files or printed. The instructor's upstream starter currently tracks a `config.bzg` with non-placeholder credential-like values. The owner should verify whether they are live and rotate them if so. Never merge that upstream Git history or config into the group repository. If a real secret is ever committed to the group repository, rotate it immediately and coordinate secure history remediation before publishing.

## Actual verification

JavaScript syntax, JSON syntax, static DOM IDs/routes, and ignore rules passed locally. User screenshots show a successful BSL v1.3.4 check, rendered desktop UI, and GitHub sign in in Codespaces. A Codespaces Join Call attempt showed `Signaling disconnected`; the Docker tunnel path is the tested path. Local BSL commands returned `command not found`. The Docker image built, its HTTPS endpoint returned HTTP 200, Nginx protected `/api/ice` from unsigned visitors, and a signed-in browser gathered a Cloudflare TURN relay candidate. The user reported a working three-person video/audio call and chat. See [test report](docs/TEST_REPORT.md) for evidence limits.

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
