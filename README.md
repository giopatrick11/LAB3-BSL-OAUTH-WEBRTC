# SyncMeet

**APCIDA · Laboratory Activity 3 · BSL v1.3.4**

SyncMeet is a browser-based team meeting room built on the instructor's Bonezegei Scripting Language (BSL) OAuth and WebRTC starter. It supports Google and GitHub sign in, an authenticated WebSocket signaling room, peer-to-peer video/audio for up to eight participants, and real-time chat. The interface has been redesigned for desktop and mobile.

> **Verification:** Docker runs BSL v1.3.4 and serves the app over HTTPS. Google and GitHub sign in, chat, and a full three-member video call with Cloudflare TURN were tested live and recorded in the [demo video](https://drive.google.com/file/d/13RxqtHeJxHOymaXexldQwXM_h78HLd_0/view). See [test results](docs/TEST_REPORT.md).

## Laboratory objectives

- Run the application on BSL v1.3.4, install the `http` package, and provide HTTPS locally or through a hosting proxy.
- Configure Google and GitHub OAuth privately, protect credentials and private keys, and keep a clean Git history.
- Redesign the login screen, video meeting, controls, and chat while preserving the BSL server architecture.
- Demonstrate a real, simultaneous group call and submit a repository link plus video link on MOLE.

## Group

| Member | GitHub username | Actual contributions |
| --- | --- | --- |
| Gio Patrick G. Cimeni | giopatrick11 | Set up the repository from the starter, redesigned the login, video call and chat UI in `public/index.html`, added `serverPort`/`useTls` support to `app.bzg`, fixed Codespaces signaling origin checks, built the Docker/nginx HTTPS setup, and added the Cloudflare TURN relay and the signaling fix for participant 0. |
| Jhunren Apiag | Jhunyy | Tested the Google sign-in (OAuth) login flow and co-tested the microphone and camera functionality for video and audio calls. |
| Edison Dasok | EdisonDasok | Tested the Github sign-in login flow and co-tested the microphone and camera functionality for video and audio calls. |

Each member should author their own commits and pull requests. Suggested assignments are in [group contributions](docs/GROUP_CONTRIBUTIONS.md).

## Technology and architecture

- **Server:** BSL v1.3.4 and its `http` package (`app.bzg`). The server handles OAuth, sessions, the static page, signaling, and chat relay.
- **Browser:** HTML, CSS, and plain JavaScript (`public/index.html`). Browser APIs handle `getUserMedia`, `RTCPeerConnection`, and WebSocket.
- **Providers:** Google OAuth 2.0 and GitHub OAuth.
- **Transport:** Local HTTPS/WSS on port 443, or public HTTPS/WSS through a Codespaces proxy to internal HTTP/WS on port 3000.
- **Media:** WebRTC peer-to-peer mesh. Google STUN assists ICE discovery. Docker can supply Cloudflare TURN credentials to signed-in browsers for restrictive networks.

```text
Google/GitHub OAuth ──callback──> BSL session cookie
Browser ──GET /api/me──> BSL session check
Browser ──WSS /signal──> BSL signaling/chat relay ──WSS──> peers
Browser <────────────── WebRTC audio/video ──────────────> peers
```

The existing BSL routes remain `/login/google`, `/login/github`, `/google-callback`, `/github-callback`, `/api/me`, `/logout`, and `/signal`. Chat messages are relayed over the same authenticated WebSocket.

## Directory structure

```text
app.bzg                 BSL OAuth, HTTPS, sessions, signaling, chat
config.example.bzg      Safe template; copy privately to config.bzg
package.json            BSL http package manifest
public/index.html       Redesigned login and meeting application
.devcontainer/          Linux Codespaces setup
Dockerfile              Linux BSL container image
compose.yaml            Local HTTPS container run configuration
.dockerignore           Excludes private files from the image build
docker/nginx.conf        WebSocket-compatible local HTTPS proxy
docker/turn_credentials.py  Internal Cloudflare TURN credential service
.env.example            Safe TURN key variable template
LICENSE                 Original MIT license
references/             Local lab materials, ignored by Git
docs/                   Guides, evidence directories, test report
LAB_COMPLETION_REPORT.md
```

## Quick start: local HTTPS

BSL v1.3.4 must be installed on a supported Windows or Linux environment. The current macOS workspace cannot run the provided runtime natively. Follow [setup guide](docs/SETUP_GUIDE.md) and confirm **`bonezegei --version` prints v1.3.4** before continuing.

```bash
cp config.example.bzg config.bzg
mkdir -p cert
openssl req -x509 -newkey rsa:4096 -keyout cert/key.pem -out cert/cert.pem -sha256 -days 365 -nodes -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
chmod 600 cert/key.pem
bonezegei --version
bzg install
bzg run
```

Replace only the OAuth placeholders in the ignored `config.bzg`. Local defaults use `https://localhost`, port 443, and direct TLS. Binding port 443 may require elevated privileges on Linux/macOS; use a suitable supported environment and follow its least-privilege port setup. Open `https://localhost` and accept the self-signed certificate warning for local development. Other group members cannot access your localhost.

**Codespaces:** Open the repository in a Linux x86_64 Codespace. The devcontainer installs the official Linux `.deb` and stops if its reported version is not v1.3.4. Set `serverPort = 3000`, `useTls = false`, and `baseUrl` and redirect URIs to the exact public HTTPS forwarded URL in the ignored config. Forward port 3000 with visibility appropriate for the team and OAuth providers. Then run `bzg install` and `bzg run`. Detailed steps: [deployment guide](docs/DEPLOYMENT_GUIDE.md).

**Docker outside Codespaces:** Use [Docker setup](docs/DOCKER_GUIDE.md) for a local HTTPS test at `https://localhost:8443`. The image checks BSL v1.3.4 and installs the BSL package; private config and certificates are mounted at run time. For a short group test, a Cloudflare Quick Tunnel can supply a temporary public HTTPS URL. For media across different networks, configure the [Cloudflare TURN option](docs/DOCKER_GUIDE.md#cloudflare-turn-for-calls-across-networks). A stable public host or named tunnel is better for a repeatable demo.

## OAuth setup

Follow [OAuth setup](docs/OAUTH_SETUP.md) to create an External Google consent screen, add group test users, create Google and GitHub web app credentials, and set exact redirect URIs. Never commit or share `config.bzg`, access tokens, session cookies, or certificates.

## Implementation notes

- The login view is a two-column SyncMeet landing screen with provider buttons, loading feedback, error feedback, and a mobile layout. Provider links still use the starter's OAuth routes.
- The meeting room uses an adaptive eight-person video grid, local preview, camera fallback, count/status, controls, and a collapsible chat drawer. Remote tiles highlight active speech when the browser exposes inbound RTP audio levels. Existing DOM IDs are preserved for the browser logic.
- Incoming and outgoing chat bubbles are distinct. Sender names and avatars are rendered with text nodes, and chat remains a WebSocket broadcast.
- `app.bzg` keeps the original OAuth/session and WebRTC signaling logic. It now accepts `serverPort` and `useTls` from the private config to work behind a TLS-terminating proxy; it also checks missing profile fields before using them.

```bzg
// app.bzg: direct TLS locally, proxy termination in Codespaces
var server = http(serverPort, 16, 8, 0, 16);
if (useTls == false) {
    server.run();
} else if (server.enableTLS(certificatePath, privateKeyPath) == -1) {
    print("TLS setup failed; the video call server was not started.");
} else {
    server.run();
}
```

```js
// public/index.html: browser transport follows the page's public scheme
socket = new WebSocket(`${location.protocol === "https:" ? "wss:" : "ws:"}//${location.host}/signal`);
```

The BSL server sets a `Secure`, `HttpOnly`, `SameSite=Lax` session cookie, validates OAuth state, checks session and Origin for `/signal`, and checks Origin for logout. The browser uses `textContent` for provider data and chat messages. The original starter repository currently tracks a `config.bzg` containing non-placeholder OAuth values; this project began with a fresh local Git history and did **not** copy that file or any original Git objects. The upstream owner should rotate any live credentials. This project's `config.bzg` and `cert/` are ignored.

## Evidence and test results

### Demo video

**Full-group live demo:** https://drive.google.com/file/d/13RxqtHeJxHOymaXexldQwXM_h78HLd_0/view

### Screenshots

**Redesigned login screen**

![SyncMeet login screen with Google and GitHub sign-in buttons](docs/screenshots/01-login.png)

**Signed in through OAuth: all three members in one call**

The header shows the signed-in user (Gio Cimeni). The remote tiles show each member's OAuth profile: Jhunren Apiag's Google profile photo and Edison Dasok's GitHub avatar.

![Meeting room with three participants signed in through Google and GitHub](docs/screenshots/02-group-call-oauth-users.png)

**Mobile view (Edison, signed in with GitHub)**

![Mobile meeting room seen from Edison's phone](docs/screenshots/03-mobile-edison-github.png)

**Group video call with real-time chat**

![Three-person call with chat messages from every member](docs/screenshots/04-group-call-chat.png)

### Terminal output logs

Captured in Docker (Ubuntu 24.04, linux/amd64). Full logs are in [docs/logs](docs/logs).

```text
$ bonezegei --version
Bonezegei Script Interpreter v1.3.4
Author: Jofel A. Batutay (Bonezegei)
Build Version: v1.3.4a (New Repo)
Platform: Linux
```

```text
$ bzg install
Reading dependencies from package.json...
  Installed   'http' for arch=x86
```

```text
$ bzg run
Running 1 script(s) concurrently...
[bzg run] Starting 'start': bonezegei app.bzg
[bzg] calling bzg_native_init in lib/http/http.so
Open https://uniform-contain-char-drama.trycloudflare.com
```

The server started with TLS enabled (`useTls = true`, port 443) and returned HTTP 200 for `https://localhost/` inside the container. The public URL was a temporary Cloudflare Quick Tunnel used for the group test.

Only capture real output and redact secrets, URLs with authorization codes, cookies, and tokens. The detailed PASS/FAIL/BLOCKED/NOT TESTED matrix is in [test report](docs/TEST_REPORT.md).

## Troubleshooting

- **Version differs from 1.3.4:** Stop and install the required release before recording evidence.
- **TLS setup fails:** Confirm `cert/cert.pem`, `cert/key.pem`, permissions, and `useTls = true` for local HTTPS. Codespaces should use `useTls = false` only behind public HTTPS.
- **Port 443 denied:** Use a supported privilege or port-forwarding setup; keep `baseUrl` and both OAuth redirects consistent with the public URL.
- **OAuth redirect mismatch:** Match protocol, host, port, and callback path exactly in the provider console and `config.bzg`.
- **Google test user blocked:** Add every member under the External app's test users while the consent screen is in testing.
- **Camera/mic denied:** Grant permission in browser settings and reload. HTTPS or localhost is required for media APIs.
- **Signaling disconnects:** Check session, Origin, Codespaces port visibility, and WSS proxy support. A full eight-client room will reject another connection.
- **Video stays disconnected:** Check ICE candidates, firewall/NAT, and whether TURN is configured; STUN alone cannot connect all networks. The Quick Tunnel carries signaling but does not relay WebRTC media.

## Attribution and license

Based on the [official MSU-IIT BSL OAuth and WebRTC starter](https://github.com/msuiit-ph/BSL_OAuth_and_WebRTC), licensed under MIT. The original copyright and license text are retained in [LICENSE](LICENSE). BSL runtime by [Bonezegei](https://github.com/bonezegei/Bonezegei_Scripting_Language).
