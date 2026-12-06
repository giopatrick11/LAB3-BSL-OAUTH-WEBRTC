# Lab 3 completion report — SyncMeet

**Group:** APCIDA  
**Date:** 6 December 2026  
**Status:** User screenshots confirm BSL v1.3.4, public login page, and GitHub sign in in Codespaces. Joining the call currently closes signaling. A Codespaces Origin-handling fix is prepared locally and needs deployment and retesting; Google sign in and the full-group demo remain pending.

## Requirement status

| Requirement | Status | Evidence / remaining action |
| --- | --- | --- |
| Official starter and attribution | COMPLETE | `app.bzg`, `public/index.html`, manifest, `.gitattributes`, and original MIT `LICENSE` retained and adapted. |
| Safe config and certificate exclusion | COMPLETE | `.gitignore` and `config.example.bzg` added; ignore rules checked. No starter `config.bzg` or Git history copied. |
| BSL backend architecture | COMPLETE in source; runtime unverified | OAuth, sessions, signaling, and chat remain in `app.bzg`. Added configurable port/TLS for a hosting proxy. |
| BSL v1.3.4 installation | COMPLETE in Codespaces | User screenshot showed interpreter v1.3.4 on Linux; unavailable on this Mac. |
| Google and GitHub OAuth | PARTIAL | GitHub sign in succeeded in user screenshot. Google sign in and error handling remain untested. |
| Local HTTPS | PARTIAL | Certificate instructions and direct TLS configuration prepared; startup cannot be tested here. |
| Shared Codespaces HTTPS/WSS | PARTIAL | Public HTTPS page and GitHub callback worked. WSS signaling disconnected on Join Call; a Host-checked proxy Origin fix is prepared locally and needs retest. |
| Login UI redesign | COMPLETE on desktop; mobile test pending | User screenshot showed branded login page. |
| Video calling and chat redesign | COMPLETE in source; live test pending | Responsive grid, local preview, avatars/fallbacks, controls, count/status, drawer, chat bubbles. |
| Full group video call | BLOCKED | Requires three members, provider logins, cameras/mics, and a shared live server. |
| README and guides | PARTIAL | Written with explicit missing outputs, usernames, contributions, screenshots, and video URL. |
| GitHub group repository and MOLE submission | PENDING | No remote, push, or submission was performed. |

## Files created or modified

- `app.bzg`: preserved BSL starter and added configurable TLS/port plus null checks.
- `public/index.html`: complete SyncMeet UI redesign and client behavior integration.
- `package.json`: SyncMeet metadata; fixed JSON syntax.
- `.gitattributes`, `LICENSE`: copied from starter without license edits.
- `.gitignore`, `config.example.bzg`: safe configuration.
- `.devcontainer/devcontainer.json`, `.devcontainer/install-bsl.sh`: Linux Codespaces setup.
- `README.md`, `LAB_COMPLETION_REPORT.md`, `docs/`: lab documentation, test report, evidence directories.
- `references/`: local manuals remain ignored and were not moved into application source.

## Security verification

`git check-ignore -v` confirmed `config.bzg`, `cert/key.pem`, `.env.local`, and `references/` are ignored. A scan of 21 project files found no private-key, GitHub-token, or Google-API-key patterns; that limited scan cannot prove that every possible secret is absent. This new local repository has **zero commits** and no remote, so it contains no prior project history to scan. No real credentials were copied into this workspace or printed. The instructor's upstream starter currently tracks a `config.bzg` with non-placeholder credential-like values. The owner should verify whether they are live and rotate them if so. Never merge that upstream Git history or config into the group repository. If a real secret is ever committed to the group repository, rotate it immediately and coordinate secure history remediation before publishing.

## Actual verification

JavaScript syntax, JSON syntax, static DOM IDs/routes, and ignore rules passed locally. User screenshots show a successful BSL v1.3.4 check, rendered desktop UI, and GitHub sign in in Codespaces. A Join Call attempt showed `Signaling disconnected`; the revised `app.bzg` has not been deployed or retested. Local BSL commands returned `command not found`, and Docker had no running daemon. See [test report](docs/TEST_REPORT.md) for every PASS, FAIL, BLOCKED, and NOT TESTED result.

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

1. Create a group GitHub repository and add this safe project without importing upstream `config.bzg` or history. Assign each member their own real branch/PR work. Fill GitHub usernames and actual contribution descriptions from the resulting commits.
2. In private provider consoles, create Google and GitHub OAuth apps and put credentials into ignored `config.bzg`. Register exact callbacks for the shared HTTPS URL.
3. Confirm BSL v1.3.4, install dependencies, start the server, and test both providers, logout, WSS, devices, chat, and a three-person call from separate devices. Investigate TURN if media fails across networks.
4. Add **genuine** version/install/server logs and the ten screenshot files listed in [submission checklist](docs/SUBMISSION_CHECKLIST.md). README currently has no real logs or screenshots.
5. Record the full-group live demo using [demo script](docs/DEMO_SCRIPT.md), upload it with viewable link permissions, and add the final URL to README.
6. If the group repository is private, add instructor `jofelbatutay` as a collaborator. Submit the repository URL and recording URL on MOLE before the deadline.

## Publication state

The project was **not** pushed or published. Suggested branches, commit subjects, and assignments are in [group contributions](docs/GROUP_CONTRIBUTIONS.md). A private repository should include the instructor collaborator before MOLE submission.
