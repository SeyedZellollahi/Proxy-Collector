from __future__ import annotations

import asyncio
import json
import re
from urllib.parse import urlparse, parse_qs

import aiohttp
from bs4 import BeautifulSoup

from .models import Proxy


PROXY_LINK_RE = re.compile(
    r"(?:tg://proxy|https?://t\.me/proxy)\?server=([^&\s]+)&port=(\d+)&secret=([A-Za-z0-9_\-=]+)"
)


def parse_link(link: str, source: str = "unknown") -> Proxy | None:
    if not link:
        return None
    link = link.strip().rstrip(".,;)")
    m = PROXY_LINK_RE.search(link)
    if m:
        host, port, secret = m.group(1), m.group(2), m.group(3)
        try:
            return Proxy(host=host, port=int(port), secret=secret, source=source)
        except ValueError:
            return None
    try:
        parsed = urlparse(link)
        if parsed.scheme in ("tg", "https", "http"):
            qs = parse_qs(parsed.query)
            if all(k in qs for k in ("server", "port", "secret")):
                return Proxy(
                    host=qs["server"][0],
                    port=int(qs["port"][0]),
                    secret=qs["secret"][0],
                    source=source,
                )
    except Exception:
        pass
    return None


async def _get(session: aiohttp.ClientSession, url: str, user_agent: str) -> str | None:
    headers = {"User-Agent": user_agent}
    for attempt in range(2):
        try:
            async with session.get(
                url, headers=headers, timeout=aiohttp.ClientTimeout(total=25)
            ) as r:
                if r.status == 200:
                    return await r.text()
                if r.status in (403, 404, 429):
                    return None
        except (aiohttp.ClientError, asyncio.TimeoutError):
            if attempt == 0:
                await asyncio.sleep(1.5)
            else:
                return None
    return None


async def fetch_telegram_channel(
    session: aiohttp.ClientSession, channel: str, user_agent: str
) -> list[Proxy]:
    url = f"https://t.me/s/{channel.lstrip('@')}"
    html = await _get(session, url, user_agent)
    if not html:
        print(f"[telegram] {channel}: failed or empty")
        return []

    proxies: list[Proxy] = []
    soup = BeautifulSoup(html, "html.parser")
    for a in soup.find_all("a", href=True):
        if "proxy" in a["href"]:
            p = parse_link(a["href"], source=f"tg:{channel}")
            if p:
                proxies.append(p)

    for m in PROXY_LINK_RE.finditer(html):
        p = parse_link(m.group(0), source=f"tg:{channel}")
        if p:
            proxies.append(p)

    print(f"[telegram] {channel}: {len(proxies)} proxies")
    return proxies


def _extract_from_json(data: object, source: str) -> list[Proxy]:
    proxies: list[Proxy] = []
    items = data if isinstance(data, list) else []
    if isinstance(data, dict):
        for key in ("proxies", "data", "items", "result"):
            if isinstance(data.get(key), list):
                items = data[key]
                break
    for item in items:
        if isinstance(item, dict):
            host = item.get("host") or item.get("server") or item.get("ip")
            port = item.get("port")
            secret = item.get("secret") or item.get("password")
            if host and port and secret:
                try:
                    proxies.append(
                        Proxy(host=str(host), port=int(port), secret=str(secret), source=source)
                    )
                except (ValueError, TypeError):
                    continue
        elif isinstance(item, str):
            p = parse_link(item, source=source)
            if p:
                proxies.append(p)
    return proxies


async def fetch_github_source(
    session: aiohttp.ClientSession, url: str, user_agent: str
) -> list[Proxy]:
    text = await _get(session, url, user_agent)
    if not text:
        print(f"[github] {url}: failed or empty")
        return []

    name = url.rsplit("/", 1)[-1]
    source = f"gh:{name}"
    proxies: list[Proxy] = []

    if text.lstrip().startswith(("{", "[")):
        try:
            data = json.loads(text)
            proxies.extend(_extract_from_json(data, source))
        except json.JSONDecodeError:
            pass

    if not proxies:
        for m in PROXY_LINK_RE.finditer(text):
            p = parse_link(m.group(0), source=source)
            if p:
                proxies.append(p)

    print(f"[github] {name}: {len(proxies)} proxies")
    return proxies


async def fetch_web_source(
    session: aiohttp.ClientSession, url: str, user_agent: str
) -> list[Proxy]:
    text = await _get(session, url, user_agent)
    if not text:
        print(f"[web] {url}: failed or empty")
        return []

    source = f"web:{urlparse(url).netloc}"
    proxies: list[Proxy] = []

    if text.lstrip().startswith(("{", "[")):
        try:
            data = json.loads(text)
            proxies.extend(_extract_from_json(data, source))
        except json.JSONDecodeError:
            pass

    for m in PROXY_LINK_RE.finditer(text):
        p = parse_link(m.group(0), source=source)
        if p:
            proxies.append(p)

    print(f"[web] {urlparse(url).netloc}: {len(proxies)} proxies")
    return proxies


async def collect_all(config: dict) -> list[Proxy]:
    settings = config.get("settings", {})
    user_agent = settings.get("user_agent", "ProxyCollector/2.0")
    connector = aiohttp.TCPConnector(limit=25, ssl=False)

    tasks = []
    async with aiohttp.ClientSession(connector=connector) as session:
        for ch in config.get("telegram_channels") or []:
            tasks.append(fetch_telegram_channel(session, ch, user_agent))
        for url in config.get("github_sources") or []:
            tasks.append(fetch_github_source(session, url, user_agent))
        for url in config.get("web_sources") or []:
            tasks.append(fetch_web_source(session, url, user_agent))

        if not tasks:
            return []

        results = await asyncio.gather(*tasks, return_exceptions=True)

    all_proxies: list[Proxy] = []
    for r in results:
        if isinstance(r, list):
            all_proxies.extend(r)
        elif isinstance(r, Exception):
            print(f"[collect] source failed: {r}")
    return all_proxies
