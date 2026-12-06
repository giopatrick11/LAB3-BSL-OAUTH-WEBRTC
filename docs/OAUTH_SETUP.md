# OAuth provider setup

Do these steps in private accounts. Copy `config.example.bzg` to ignored `config.bzg` first. The app uses exact redirect URIs and an OAuth state check.

## Google

1. In [Google Cloud Console](https://console.cloud.google.com/), create/select a project.
2. Open **APIs & Services → OAuth consent screen**. Choose **External**, complete app name, support email, and required fields. While in testing, add all three group members as test users.
3. Open **APIs & Services → Credentials → Create Credentials → OAuth client ID**. Choose **Web application**.
4. Add the exact authorized redirect URI: `https://localhost/google-callback` for local development, or `https://YOUR_PUBLIC_HOST/google-callback` for the shared deployment. Include any public port if present. Add both as needed. The app's matching `googleRedirectUri` must be identical.
5. Put the client ID and client secret privately into `googleClientId` and `googleClientSecret` in `config.bzg`.

## GitHub

1. In GitHub, open **Settings → Developer settings → OAuth Apps → New OAuth App**.
2. Set the homepage to the exact `baseUrl`, such as `https://localhost` or the public Codespaces HTTPS URL.
3. Set the callback to `https://localhost/github-callback` or `https://YOUR_PUBLIC_HOST/github-callback`.
4. Register the app, then copy the client ID and generate a client secret. Put them privately into `githubClientId` and `githubClientSecret` in `config.bzg`.
5. If using distinct local and public callback URLs, create separate GitHub OAuth Apps if the provider permits only one callback URL per app.

## Config and validation

Set `baseUrl`, `googleRedirectUri`, and `githubRedirectUri` to the exact public origin and paths. Do not add a trailing slash to `baseUrl`; the backend compares it to the browser's `Origin` header. Local settings use `https://localhost`; Codespaces settings use the forwarded `https://...app.github.dev` URL. Both providers must redirect to the same running BSL server.

After configuring, test sign-in through each button, `/api/me`, logout, and session expiry. Do not paste client secrets, authorization codes, access tokens, cookies, or full OAuth callback URLs into logs, screenshots, issues, or commits. If a secret appears in Git history, rotate it at the provider and coordinate history cleanup before publication.
