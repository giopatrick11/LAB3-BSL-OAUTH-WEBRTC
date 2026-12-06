# HTTPS and shared deployment

For a container-based alternative, see [Docker setup](DOCKER_GUIDE.md). Local Docker uses `https://localhost:8443`; a full-group demo outside Codespaces needs a public host and trusted HTTPS.

## Local option

Use the certificate command in [setup guide](SETUP_GUIDE.md), `serverPort = 443`, and `useTls = true`. The BSL server terminates HTTPS/WSS itself. This option is for one machine unless that machine is securely reachable by all members and the OAuth callback URL is a valid shared host. Browsers require a secure context for media access.

## GitHub Codespaces option

1. Open the group repository in a **Linux x86_64** GitHub Codespace. The devcontainer downloads the official Linux `.deb` and verifies the command reports **v1.3.4**; a version mismatch halts setup. Do not substitute a later runtime without instructor approval.
2. In the Codespaces **Ports** panel, forward TCP port **3000** and set visibility to **Public** so all three members and the OAuth providers can reach it. Leave the forwarded port's internal protocol set to **HTTP**: Codespaces still gives visitors an HTTPS URL, while switching the port protocol to HTTPS can revert a public port to private. Note the exact URL, for example `https://YOUR-CODESPACE-3000.app.github.dev`. If organization policy prevents public ports, use another HTTPS hosting option.
3. Copy `config.example.bzg` to `config.bzg`. Set `serverPort = 3000`, `useTls = false`, and `baseUrl` to that exact HTTPS origin. Set both redirect URIs by appending `/google-callback` and `/github-callback`. The proxy supplies public TLS; the BSL server handles internal HTTP/WS. Keep the Codespace's own ingress and port access settings consistent with OAuth redirects.
4. Register the exact public callback URLs with Google and GitHub. Put private credentials in ignored `config.bzg`.
5. Run `bonezegei --version`, `bzg install`, and `bzg run`. Visit the public HTTPS URL from each member's device. Confirm `/api/me` after login and that `/signal` upgrades to WSS through the proxy.
6. Keep the Codespace running during the full-group recording. A restarted Codespace can receive a different URL; update OAuth settings and config if that happens.

After restarting or re-adding the port, check visibility again; GitHub may return a public forwarded port to private.

A forwarded port marked private may block OAuth provider callbacks or other members. Public visibility exposes the sign-in page, so use private credentials and active session checks. `Secure` cookies remain valid because the browser sees HTTPS. The app uses `location.host` and the page scheme for WSS. Do not expose internal plain HTTP directly on the internet.

Codespaces may rewrite the browser's `Origin` header to `http://localhost:3000` when forwarding to the container. The BSL backend accepts that specific proxy value only when the forwarded `Host` also matches `baseUrl`; it still requires an authenticated session for `/signal`. If Join Call closes immediately, check the BSL terminal for a non-sensitive `path mismatch`, `origin mismatch`, or `missing session` message, and verify the public URL and port configuration.

## Connectivity

This is a peer-to-peer mesh with up to eight participants. Each browser must reach the signaling server and exchange ICE candidates. The default public STUN server assists address discovery. Strict NATs, campus firewalls, or symmetric NAT can still prevent media connections; obtain and configure a trusted TURN service if the live test shows ICE failures. Test from distinct networks before recording.
