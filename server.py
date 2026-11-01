"""
Hardened Python Companion HTTP & Dataset API Server (`server.py`).

Provides 100% route and security-header parity with `scripts/dev_server.mjs` using only
the Python standard library (`http.server`, `csv`, `json`, `urllib.parse`).
"""

from __future__ import annotations

import csv
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent

SECURITY_HEADERS = {
    "Content-Security-Policy": (
        "default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; "
        "base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
    ),
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Cross-Origin-Resource-Policy": "same-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=()",
    "Cache-Control": "no-store",
}

MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".csv": "text/csv; charset=utf-8",
    ".md": "text/markdown; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".svg": "image/svg+xml",
    ".pdf": "application/pdf",
    ".png": "image/png",
}

ALLOWED_PUBLIC_DIRS = {"assets", "data", "docs", "pages", "schemas", "hackathon-idea-prep", "hackathon-solution-draft"}
FORBIDDEN_PREFIXES = ("/src/", "/scripts/", "/tests/", "/.git/", "/.github/")
FORBIDDEN_EXACT = {
    "/server.py",
    "/package.json",
    "/pyproject.toml",
    "/.env",
    "/.env.example",
    "/.gitignore",
    "/.gitattributes",
    "/.editorconfig",
    "/.nvmrc",
    "/.python-version",
}


class EnexisRequestHandler(BaseHTTPRequestHandler):
    server_version = "EnexisResearchHTTP/2.1"
    sys_version = ""

    def log_message(self, fmt: str, *args: object) -> None:
        if os.environ.get("ENEXIS_SERVER_QUIET") == "1":
            return
        super().log_message(fmt, *args)

    def _send_bytes(
        self,
        status: int,
        content_type: str,
        body: bytes,
        head_only: bool = False,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        self.send_response(status)
        for k, v in SECURITY_HEADERS.items():
            self.send_header(k, v)
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if not head_only:
            self.wfile.write(body)

    def _send_json(
        self,
        status: int,
        payload: object,
        head_only: bool = False,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        raw = (json.dumps(payload, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
        self._send_bytes(status, "application/json; charset=utf-8", raw, head_only, extra_headers)

    def _handle(self, head_only: bool) -> None:
        raw_url = self.path or "/"
        lower_raw = raw_url.lower()
        if "\\" in raw_url or "%5c" in lower_raw or "%2e%2e" in lower_raw or "%00" in lower_raw or ".." in raw_url:
            self._send_json(403, {"error": "Forbidden path sequence"}, head_only)
            return

        parsed = urlparse(raw_url)
        pathname = unquote(parsed.path)
        query = parse_qs(parsed.query)

        if "\\" in pathname or ".." in pathname or "\x00" in pathname:
            self._send_json(403, {"error": "Forbidden path"}, head_only)
            return

        if pathname == "/.well-known/security.txt":
            sec_path = ROOT_DIR / ".well-known" / "security.txt"
            if sec_path.is_file():
                self._send_bytes(200, "text/plain; charset=utf-8", sec_path.read_bytes(), head_only)
                return
            self._send_json(404, {"error": "Not Found"}, head_only)
            return

        segments = [seg for seg in pathname.split("/") if seg]
        if (
            any(seg.startswith(".") for seg in segments)
            or (len(segments) > 1 and segments[0] != "api" and segments[0] not in ALLOWED_PUBLIC_DIRS)
            or pathname in FORBIDDEN_EXACT
            or any(pathname.startswith(pref) for pref in FORBIDDEN_PREFIXES)
            or pathname.endswith(".py")
            or pathname.endswith(".mjs")
        ):
            self._send_json(403, {"error": "Forbidden resource"}, head_only)
            return

        if pathname == "/api/health":
            self._send_json(
                200,
                {
                    "status": "ok",
                    "project": "enexis-grid-congestion-research",
                    "version": "2.2.0",
                    "stations": 119,
                    "clusters": 20,
                    "provinces": 12,
                    "marketEntities": 24,
                },
                head_only,
            )
            return

        if pathname == "/api/stations":
            with (ROOT_DIR / "data" / "enexis_hs_ms_stations_ip2026_matrix.csv").open("r", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            prov = query.get("province", [None])[0]
            if prov:
                rows = [r for r in rows if r["province"].lower() == prov.lower()]
            self._send_json(200, {"count": len(rows), "stations": rows}, head_only)
            return

        if pathname == "/api/clusters":
            with (ROOT_DIR / "data" / "enexis_grootverbruikers_industrial_clusters.csv").open("r", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            prov = query.get("province", [None])[0]
            domain = query.get("domain", [None])[0]
            if prov:
                rows = [r for r in rows if r["province"].lower() == prov.lower()]
            if domain:
                rows = [r for r in rows if r["grid_operator_domain"].lower() == domain.lower()]
            self._send_json(200, {"count": len(rows), "clusters": rows}, head_only)
            return

        if pathname == "/api/provinces":
            data = (ROOT_DIR / "data" / "nl_provinces_pdok_cbs_2024.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/api/schema":
            data = (ROOT_DIR / "data" / "enexis_v2_data_schema_and_lineage.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/api/market":
            data = (ROOT_DIR / "data" / "nl_energy_market_and_edsn.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/api/congestion":
            data = (ROOT_DIR / "data" / "nl_grid_congestion_economics_and_solutions.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/api/powerup":
            data = (ROOT_DIR / "data" / "powerup_drenthe_hackathon_tracks.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/api/ideas":
            data = (ROOT_DIR / "data" / "powerup_winning_ideas.json").read_bytes()
            self._send_bytes(200, "application/json; charset=utf-8", data, head_only)
            return

        if pathname == "/":
            rel_target = "index.html"
        elif pathname in ("/start", "/start.html"):
            rel_target = "pages/start.html"
        elif pathname in ("/3d", "/grid_congestion_3d.html"):
            rel_target = "pages/grid_congestion_3d.html"
        elif pathname in ("/market", "/energy_market_nl.html"):
            rel_target = "pages/energy_market_nl.html"
        elif pathname in ("/congestion", "/grid_congestion_nl.html"):
            rel_target = "pages/grid_congestion_nl.html"
        elif pathname in ("/dashboard", "/scale", "/congestion_scale_dashboard.html"):
            rel_target = "pages/congestion_scale_dashboard.html"
        elif pathname in ("/powerup", "/hackathon", "/powerup_drenthe.html"):
            rel_target = "pages/powerup_drenthe.html"
        elif pathname in ("/ideas", "/winning-ideas", "/hackathon_winning_ideas.html"):
            rel_target = "pages/hackathon_winning_ideas.html"
        elif pathname == "/widget":
            rel_target = "assets/enexis_congestion_map_inline_widget.html"
        else:
            rel_target = pathname.lstrip("/")

        resolved = (ROOT_DIR / rel_target).resolve()
        if ROOT_DIR.resolve() not in resolved.parents and resolved != (ROOT_DIR / "index.html").resolve():
            self._send_json(403, {"error": "Forbidden traversal"}, head_only)
            return

        if not resolved.is_file():
            self._send_json(404, {"error": "Not Found"}, head_only)
            return

        mime = MIME_TYPES.get(resolved.suffix.lower())
        if not mime:
            self._send_json(403, {"error": "Unsupported media type"}, head_only)
            return

        self._send_bytes(200, mime, resolved.read_bytes(), head_only)

    def do_GET(self) -> None:  # noqa: N802
        self._handle(head_only=False)

    def do_HEAD(self) -> None:  # noqa: N802
        self._handle(head_only=True)

    def do_POST(self) -> None:  # noqa: N802
        self._send_json(405, {"error": "Method Not Allowed"}, extra_headers={"Allow": "GET, HEAD"})

    def do_PUT(self) -> None:  # noqa: N802
        self._send_json(405, {"error": "Method Not Allowed"}, extra_headers={"Allow": "GET, HEAD"})

    def do_DELETE(self) -> None:  # noqa: N802
        self._send_json(405, {"error": "Method Not Allowed"}, extra_headers={"Allow": "GET, HEAD"})


def main() -> None:
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8765"))
    httpd = ThreadingHTTPServer((host, port), EnexisRequestHandler)
    actual_port = httpd.server_address[1]
    print(f"Enexis Grid Congestion Python Server listening on http://{host}:{actual_port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
