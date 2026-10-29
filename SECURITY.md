# Security Policy & Architecture (`SECURITY.md`)

## Supported Versions

| Version | Path | Supported |
| :--- | :--- | :---: |
| **`2.2.x`** | Canonical Root (`./`) | **Yes** |
| `< 2.1.0` | Retired Legacy Milestones | Superseded by `2.2.x` |

---

## Security Controls

1. **Zero External Supply-Chain & Zero CDN Attack Surface:**
   - Both the interactive workbench ([`index.html`](./index.html)) and the companion local servers ([`scripts/dev_server.mjs`](./scripts/dev_server.mjs) and [`server.py`](./server.py)) run on 100% Python and Node.js standard libraries with **zero third-party npm packages** and **zero external CDN scripts, stylesheets, fonts, or map tiles**.
2. **Strict Content Security Policy & Event Delegation:**
   - Zero inline `on*=` HTML event attributes (`onclick`, `onchange`, `onerror`, etc.) exist anywhere in [`index.html`](./index.html) or [`assets/enexis_congestion_map_inline_widget.html`](./assets/enexis_congestion_map_inline_widget.html).
   - Outbound links to institutional primary sources strictly include `rel="noopener noreferrer"`.
3. **Client-Side Scenario Import Validation:**
   - Drag-and-drop / file-picker scenario imports reject unsupported extensions (allowing only `.json` and `.csv`), enforce a strict `2.0 MB` payload ceiling before parsing, and guard against prototype pollution.
4. **Hardened Local HTTP Servers (`127.0.0.1` Default):**
   - Bind to loopback (`127.0.0.1`) by default.
   - Emit `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Resource-Policy: same-origin`, and `Permissions-Policy`.
   - Enforce an explicit `GET`/`HEAD` method allowlist (`405 Method Not Allowed` otherwise) and block path traversal (`..`, `%2e%2e`, `%5c`, `\`), null bytes, dotfiles (other than [`/.well-known/security.txt`](./.well-known/security.txt)), and internal source directories (`/src/`, `/scripts/`, `/tests/`) with `403 Forbidden`.

---

## Reporting a Vulnerability

Please report security findings via the channel listed in [`/.well-known/security.txt`](./.well-known/security.txt) rather than opening a public issue containing exploit details. Include reproduction steps, affected file/line references, and expected vs. observed behavior.
