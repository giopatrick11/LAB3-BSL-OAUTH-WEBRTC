# Docker setup without Codespaces

Docker can run the required Linux BSL runtime on macOS, including Apple silicon through `linux/amd64` emulation. This is useful for isolating a Codespaces port-proxy problem. Docker alone only serves the host; a temporary Quick Tunnel or public host gives teammates a shared HTTPS address.

## Local HTTPS test

1. Start Docker Desktop. Confirm `docker info` succeeds.
2. Create the private config if it does not already exist: `cp config.example.bzg config.bzg`. Edit **only** the ignored `config.bzg`:

   ```bzg
   var baseUrl = "https://localhost:8443";
   var googleRedirectUri = "https://localhost:8443/google-callback";
   var githubRedirectUri = "https://localhost:8443/github-callback";
   var serverPort = 443;
   var useTls = true;
   ```

   Keep your real provider client IDs and secrets in the same ignored file. Do not overwrite a config that already contains credentials. `git check-ignore -v config.bzg` should confirm it is excluded.
3. Generate a local certificate if `cert/cert.pem` and `cert/key.pem` do not already exist:

   ```bash
   mkdir -p cert
   openssl req -x509 -newkey rsa:4096 -keyout cert/key.pem -out cert/cert.pem -sha256 -days 365 -nodes -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
   chmod 600 cert/key.pem
   ```

4. Add the two `https://localhost:8443/...` callback URLs to the provider applications. GitHub OAuth Apps and Google web clients can retain their Codespaces callback URLs as additional entries. Match the URL in `config.bzg` exactly.
5. Run `docker compose up --build`. The image build downloads the official Linux x86 package, checks that `bonezegei --version` contains **v1.3.4**, and runs `bzg install`. If the package has changed, the build stops instead of silently using another version. Compose starts BSL and a local Nginx proxy. The proxy preserves WebSocket signaling through Cloudflare by forwarding the `Sec-WebSocket-Key` header in the capitalization BSL expects.
6. Visit `https://localhost:8443`. Accept the self-signed certificate warning for local testing, sign in, and click **Join call**. In another terminal, use `docker compose logs -f syncmeet` to inspect any non-sensitive signaling rejection message. Stop with `Ctrl+C` or `docker compose down`.

Docker Compose binds the Nginx proxy's port 8443 to **127.0.0.1** by default, so this setup is reachable only from the host. The BSL container is available only on the internal Compose network. The app's secure cookie and WSS connection require the HTTPS URL above. Local testing may be slower on Apple silicon because the available BSL package is Linux x86_64.

## Temporary public URL for a group test

With Docker running, start `cloudflared` in a second terminal:

```bash
cloudflared tunnel --protocol http2 --url https://localhost:8443 --origin-ca-pool cert/cert.pem
```

Copy the `https://...trycloudflare.com` URL it prints. In the ignored `config.bzg`, set `baseUrl` to that URL and set `googleRedirectUri` and `githubRedirectUri` to the same URL plus `/google-callback` and `/github-callback`. Keep `serverPort = 443` and `useTls = true`. Run `docker compose restart syncmeet`, then add the two exact callback URLs to the Google and GitHub OAuth apps before trying sign in at the public URL. The local certificate is trusted by `cloudflared` through `--origin-ca-pool`; visitors see Cloudflare's public HTTPS certificate.

Keep Docker Desktop, the container, and `cloudflared` running throughout the group test. Anyone with the temporary URL can reach the sign-in page. Quick Tunnel URLs are temporary and can change on restart; update `config.bzg` and the provider callback URLs whenever the address changes. Test GitHub and Google sign in, signaling, chat, and two- or three-person media from separate devices. Google may reject a shared temporary domain under its OAuth domain rules; if so, use a domain you control with a named tunnel or public host. The app currently uses a public STUN server, so restrictive networks may still require TURN for media.

## Cloudflare TURN for calls across networks

The Quick Tunnel carries the web page, OAuth callbacks, chat, and WebSocket signaling. WebRTC media uses a separate peer connection and may need TURN when direct ICE stays in `checking` or `failed`. The Docker setup includes an internal TURN credential service. Nginx checks the BSL sign-in session before it serves `/api/ice`; the Cloudflare key remains in the container and only short-lived credentials reach signed-in browsers.

1. In the [Cloudflare dashboard, open Realtime → TURN Server](https://developers.cloudflare.com/realtime/turn/generate-credentials/#create-a-turn-key) and create a TURN key. Save its **Turn Token ID (`uid`)** and matching **API Token (secret)** privately. Cloudflare shows the secret only once. The separate **Serverless SFU** page creates an App ID and API Token for a different product; those values do not work for TURN credential generation.
2. In the project directory, run `cp .env.example .env`. Edit the ignored `.env` file and set `TURN_KEY_ID` to the key ID and `TURN_KEY_API_TOKEN` to the **TURN key secret**. Do not use an OAuth client secret or a general Cloudflare account API token. Do not paste either value into chat, commit it, or put it in `config.bzg`.
3. Run `docker compose up -d --build`. This starts the internal credential service and reloads Nginx. The Quick Tunnel can remain running if the Docker host port stays the same. Everyone must refresh and sign in again if the BSL container restarts.
4. While signed in at the public URL, open Chrome DevTools Console and run `fetch('/api/ice').then(r => r.json()).then(x => ({turnConfigured: x.turnConfigured, urls: x.iceServers.flatMap(s => s.urls)}))`. Confirm `turnConfigured: true` and at least one `turn:` or `turns:` URL. Do not share the full response because it contains temporary TURN credentials.
5. Have all participants **Leave call**, refresh, and **Join call** again so each new peer connection uses the TURN settings. Test all three people together. A successful connection may still use a direct path; TURN is available as a fallback.

If `/api/ice` says `turnConfigured: false`, check that both values are present in `.env` and recreate the TURN service with `docker compose up -d --force-recreate turn_credentials`. If Cloudflare rejects the key, the call can still join using STUN, but media across restrictive networks may fail. Check `docker compose ps` and the TURN key in Cloudflare. Cloudflare's `404: cannot find specified key` means the ID is not a TURN key UID; neither a Cloudflare Account ID nor a Serverless SFU App ID is interchangeable. The endpoint returns `401` to a signed-out visitor. Cloudflare's [TURN FAQ](https://developers.cloudflare.com/realtime/turn/faq/) currently lists a 1,000 GB free tier, then $0.05 per GB of outbound TURN traffic; STUN is free.

## Full-group demo outside Codespaces

Use a public Linux host with a domain, a trusted TLS certificate, and firewall access to port 443. Place the certificate and key under the ignored `cert/` directory; set `baseUrl` and both OAuth redirects to that exact public domain, with `serverPort = 443` and `useTls = true`. On that host, run:

```bash
SYNCMEET_BIND_IP=0.0.0.0 SYNCMEET_HOST_PORT=443 docker compose up -d --build
```

Do this only after the domain resolves to that host and the certificate is trusted by participants' browsers. If the installed certificate covers the public domain rather than `localhost`, set `proxy_ssl_name` in `docker/nginx.conf` to that domain so the proxy can verify BSL's certificate. Docker port publishing makes the host reachable, but it does not provide a public address or certificate by itself. Test from each group member's device and network before recording. A temporary Quick Tunnel is another option for a short demo without a public host.

## If signaling still disconnects

Check `docker compose logs -f syncmeet` for `path mismatch`, `origin mismatch`, or `missing session`. A failure that also happens on local Docker points to the BSL application/session or WebSocket library rather than only the Codespaces proxy. Save the non-sensitive error line for diagnosis; do not paste OAuth values or cookies.
