#!/usr/bin/env python
"""
MultiLipi Nexus Stress Lab - Standalone Edge Server
Lightweight, zero-external-dependency HTTP server for extreme edge case testing.

Features:
- Native Subdirectory Locale Routing (/sq/, /da/, /ja/, /de-ch/, /ar/, /hi/)
- Automatic RTL HTML Attribute Injection for /ar/
- Server-Side Rendering (SSR) Mock Header & Attribute Emulation
- WordPress MultiLipi REST API Mocks (/wp-json/multilipi/v1/*)
- Clean Content-Type & CORS Headers
"""

import os
import sys
import json
import time
import uuid
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent
SUPPORTED_LOCALES = ["sq", "da", "ja", "de-ch", "ar", "hi"]
RTL_LOCALES = ["ar", "he", "fa", "ur"]

MOCK_SWITCHER_CONFIG = {
    "switcherData": {
        "language_order": ["en", "sq", "da", "ja", "de-ch", "ar", "hi"],
        "switcher_type": "floating",
        "positionVar": "floating",
        "position_from": "lb",
        "leftVar": 40,
        "bottomVar": 40,
        "style_choice": "default",
        "show_langs": True,
        "show_flag": True,
        "rtl_support": True
    }
}


class NexusStressServerHandler(BaseHTTPRequestHandler):
    server_version = "MultiLipi-Nexus-StressLab/2.4"

    def _set_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-Requested-With, X-MultiLipi-Token")

    def do_OPTIONS(self):
        self.send_response(204)
        self._set_cors_headers()
        self.end_headers()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # REST Mock 1: View Token
        if path == "/wp-json/multilipi/v1/view-token":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else "{}"
            try:
                data = json.loads(body)
            except Exception:
                data = {}

            resp = {
                "view_token": str(uuid.uuid4()),
                "lang": data.get("lang", "sq"),
                "status": "authorized",
                "expires_in": 3600
            }
            payload = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._set_cors_headers()
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        # REST Mock 2: Translate Endpoint
        if path == "/wp-json/multilipi/v1/translate":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else "{}"
            try:
                data = json.loads(body)
            except Exception:
                data = {}

            sents = data.get("sents", [])
            lang = data.get("lang", "sq")
            
            # Simple deterministic translation mock
            translated_sents = [f"[{lang.upper()}] {s}" for s in sents]
            resp = {
                "content": translated_sents,
                "meta_title": f"[{lang.upper()}] MultiLipi Nexus",
                "meta_desc": f"[{lang.upper()}] Enterprise edge testing portal",
                "status": 200,
                "cached": False
            }
            payload = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._set_cors_headers()
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        self.send_error(404, "Endpoint Not Found")

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        if not path:
            path = "/"

        # REST Mock: Switcher Settings
        if path == "/wp-json/multilipi/v1/switcher-settings":
            payload = json.dumps(MOCK_SWITCHER_CONFIG).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._set_cors_headers()
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        # Health API
        if path == "/api/health":
            resp = {
                "status": "healthy",
                "server": self.server_version,
                "timestamp": time.time(),
                "supported_locales": SUPPORTED_LOCALES
            }
            payload = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self._set_cors_headers()
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        # Handle Subdirectory Locale Routing (/sq/, /ja/, etc.)
        detected_locale = "en"
        relative_path = path

        parts = [p for p in path.split("/") if p]
        if parts and parts[0] in SUPPORTED_LOCALES:
            detected_locale = parts[0]
            sub_parts = parts[1:]
            relative_path = "/" + "/".join(sub_parts) if sub_parts else "/"

        # Resolve Static File
        if relative_path == "/":
            file_path = BASE_DIR / "index.html"
        else:
            file_path = BASE_DIR / relative_path.lstrip("/")

        # Auto append .html if extension is omitted
        if not file_path.exists() and (BASE_DIR / f"{relative_path.lstrip('/')}.html").exists():
            file_path = BASE_DIR / f"{relative_path.lstrip('/')}.html"

        if not file_path.exists() or file_path.is_dir():
            self.send_error(404, f"File Not Found: {relative_path}")
            return

        # Serve static asset or HTML
        ext = file_path.suffix.lower()
        content_type_map = {
            ".html": "text/html; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".json": "application/json; charset=utf-8",
            ".txt": "text/plain; charset=utf-8",
            ".svg": "image/svg+xml",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".ico": "image/x-icon"
        }
        content_type = content_type_map.get(ext, "application/octet-stream")

        try:
            with open(file_path, "rb") as f:
                content = f.read()

            # If HTML and localized, simulate MultiLipi SSR Attributes
            if ext == ".html":
                text = content.decode("utf-8", errors="replace")
                
                # Inject SSR data attributes and language tag
                dir_attr = ' dir="rtl"' if detected_locale in RTL_LOCALES else ''
                ssr_attrs = f'data-multilipi-server-rendered="1" data-multilipi-cache-language="{detected_locale}"{dir_attr}'
                
                # Replace <html lang="...">
                import re
                text = re.sub(r'<html[^>]*>', f'<html lang="{detected_locale}" {ssr_attrs}>', text, count=1)
                content = text.encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self._set_cors_headers()
            if ext == ".html":
                self.send_header("X-MultiLipi-SSR", "active")
                self.send_header("X-MultiLipi-Locale", detected_locale)
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        except Exception as e:
            self.send_error(500, f"Internal Server Error: {e}")


# Vercel Serverless Function Handler Alias
handler = NexusStressServerHandler


def run_server(host="127.0.0.1", port=8088):
    server_address = (host, port)
    httpd = HTTPServer(server_address, NexusStressServerHandler)
    print("=" * 70)
    print(f" MultiLipi Nexus Extreme Edge Stress Lab Server Active")
    print(f" URL: http://{host}:{port}/")
    print(f" Localized Subpaths: {', '.join(['/' + l + '/' for l in SUPPORTED_LOCALES])}")
    print(f" Root Directory: {BASE_DIR}")
    print("=" * 70)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Server shutting down cleanly...")
        httpd.server_close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MultiLipi Nexus Stress Lab Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host binding address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8088, help="Port to listen on (default: 8088)")
    args = parser.parse_args()

    run_server(args.host, args.port)
