# Setup guide

1. Use a Windows or Linux environment with Bonezegei Scripting Language **v1.3.4**. This project was prepared on macOS, where `bonezegei` and `bzg` were unavailable. Linux x86_64 Codespaces is the recommended shared development environment. The devcontainer installs the official Linux package and checks the version; if the package has changed, obtain v1.3.4 from the runtime maintainer before proceeding.
2. Verify `bonezegei --version` reports **v1.3.4**. Save a genuine screenshot or redacted text log.
3. From the project root, run `cp config.example.bzg config.bzg`. Edit only the ignored copy. Set the OAuth credentials and exact callback URLs described in [OAuth setup](OAUTH_SETUP.md).
4. For local direct HTTPS, keep `serverPort = 443`, `useTls = true`, and `baseUrl = "https://localhost"`. Generate an untracked self-signed certificate:

   ```bash
   mkdir -p cert
   openssl req -x509 -newkey rsa:4096 -keyout cert/key.pem -out cert/cert.pem -sha256 -days 365 -nodes -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
   chmod 600 cert/key.pem
   ```

5. Run `bzg install`, then `bzg run`. The starter manifest requires the BSL `http` package. Confirm the actual server output, then open `https://localhost`. Port 443 may require privileged binding on Linux. The browser will warn about a self-signed local certificate.
6. Sign in with each provider, join a call, test toggles and chat, then run the group demo from a **shared, publicly reachable HTTPS URL**. Localhost cannot be used by other participants on different devices.

No real OAuth values, certificates, or runtime outputs are included in the repository. See [deployment guide](DEPLOYMENT_GUIDE.md) for Codespaces.
