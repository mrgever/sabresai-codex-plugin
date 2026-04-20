#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar


class ApiError(RuntimeError):
    pass


class PostAgentClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.cookies = CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies))
        self.csrf_token: str | None = None

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def _cookie(self, name: str) -> str | None:
        for cookie in self.cookies:
            if cookie.name == name:
                return cookie.value
        return None

    def fetch_csrf(self) -> str:
        req = urllib.request.Request(self._url("/api/auth/csrf"), method="GET")
        with self.opener.open(req) as response:
            data = json.loads(response.read().decode("utf-8"))
        self.csrf_token = self._cookie("socialai_csrf") or data.get("csrfToken")
        if not self.csrf_token:
            raise ApiError("CSRF token was not issued")
        return self.csrf_token

    def _request(self, method: str, path: str, body: dict | None = None, use_csrf: bool = False) -> dict:
        headers = {}
        payload = None
        if body is not None:
            payload = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        if use_csrf:
            if not self.csrf_token:
                self.fetch_csrf()
            headers["x-csrf-token"] = self.csrf_token or ""

        req = urllib.request.Request(self._url(path), data=payload, headers=headers, method=method)
        try:
            with self.opener.open(req) as response:
                raw = response.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                parsed = json.loads(raw)
            except Exception:
                parsed = {"error": raw or exc.reason}
            raise ApiError(f"{method} {path} -> {exc.code}: {json.dumps(parsed, ensure_ascii=False)}") from exc

    def login(self, email: str, password: str) -> dict:
        self.fetch_csrf()
        result = self._request("POST", "/api/auth/login", {"email": email, "password": password}, use_csrf=True)
        self.csrf_token = self._cookie("socialai_csrf") or self.csrf_token
        return result

    def health(self) -> dict:
        return self._request("GET", "/api/health")

    def generate(self, content_type: str, count: int) -> dict:
        return self._request("POST", "/api/agent/generate", {"content_type": content_type, "count": count}, use_csrf=True)

    def session(self, session_id: str) -> dict:
        return self._request("GET", f"/api/agent/sessions/{urllib.parse.quote(session_id)}/posts")

    def approve(self, post_id: str) -> dict:
        return self._request("PATCH", f"/api/agent/posts/{urllib.parse.quote(post_id)}/approve", use_csrf=True)

    def skip(self, post_id: str) -> dict:
        return self._request("PATCH", f"/api/agent/posts/{urllib.parse.quote(post_id)}/skip", use_csrf=True)

    def edit(self, post_id: str, caption: str, hashtags: list[str] | None) -> dict:
        return self._request(
            "PUT",
            f"/api/agent/posts/{urllib.parse.quote(post_id)}/caption",
            {"caption": caption, "hashtags": hashtags},
            use_csrf=True,
        )

    def publish(self, post_ids: list[str]) -> dict:
        return self._request("POST", "/api/agent/posts/publish-batch", {"post_ids": post_ids}, use_csrf=True)


def _print(data: dict) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_health(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    _print(client.health())
    return 0


def cmd_generate(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.generate(args.content_type, args.count))
    return 0


def cmd_session(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.session(args.session_id))
    return 0


def cmd_approve(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.approve(args.post_id))
    return 0


def cmd_skip(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.skip(args.post_id))
    return 0


def cmd_edit(args: argparse.Namespace) -> int:
    hashtags = [item.strip() for item in (args.hashtags or "").split(",") if item.strip()] or None
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.edit(args.post_id, args.caption, hashtags))
    return 0


def cmd_publish(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    _print(client.publish(args.post_ids))
    return 0


def cmd_demo(args: argparse.Namespace) -> int:
    client = PostAgentClient(args.base_url)
    client.login(args.email, args.password)
    generation = client.generate(args.content_type, args.count)
    session_id = generation["session_id"]

    posts = []
    for _ in range(args.poll_attempts):
        response = client.session(session_id)
        posts = response.get("posts", [])
        if posts:
            break
        time.sleep(args.poll_interval)

    result: dict = {"generation": generation, "posts": posts}
    if not posts:
        _print(result)
        return 0

    approved = []
    if args.auto_approve:
        for post in posts:
            approved.append(client.approve(post["id"]))
        result["approved"] = approved

    if args.publish:
        post_ids = [item["id"] for item in approved] if approved else [posts[0]["id"]]
        result["published"] = client.publish(post_ids)

    _print(result)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Sabres AI post-agent helper")
    sub = parser.add_subparsers(dest="command", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--base-url", default=os.getenv("SABRES_APP_URL", "http://localhost:3000"), help="SabresAi app base URL")

    health = sub.add_parser("health", help="Check gateway health", parents=[common])
    health.set_defaults(func=cmd_health)

    for name, func in [
        ("generate", cmd_generate),
        ("session", cmd_session),
        ("approve", cmd_approve),
        ("skip", cmd_skip),
        ("edit", cmd_edit),
        ("publish", cmd_publish),
        ("demo", cmd_demo),
    ]:
        p = sub.add_parser(name, parents=[common])
        if name != "health":
            p.add_argument("--email", required=True)
            p.add_argument("--password", required=True)
        if name == "generate":
            p.add_argument("--content-type", choices=["text", "image", "video"], default="text")
            p.add_argument("--count", type=int, default=3)
        elif name == "session":
            p.add_argument("--session-id", required=True)
        elif name in {"approve", "skip"}:
            p.add_argument("--post-id", required=True)
        elif name == "edit":
            p.add_argument("--post-id", required=True)
            p.add_argument("--caption", required=True)
            p.add_argument("--hashtags", default="")
        elif name == "publish":
            p.add_argument("--post-ids", nargs="+", required=True)
        elif name == "demo":
            p.add_argument("--content-type", choices=["text", "image", "video"], default="text")
            p.add_argument("--count", type=int, default=2)
            p.add_argument("--poll-attempts", type=int, default=8)
            p.add_argument("--poll-interval", type=int, default=3)
            p.add_argument("--auto-approve", action="store_true")
            p.add_argument("--publish", action="store_true")
        p.set_defaults(func=func)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except ApiError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
