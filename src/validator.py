from __future__ import annotations

import asyncio
import os
import time

from .models import Proxy


def _valid_secret(secret: str) -> bool:
    if not secret:
        return False
    s = secret.lower()
    if len(s) % 2 != 0:
        return False
    try:
        int(s, 16)
    except ValueError:
        return False
    return len(s) >= 32


async def _tcp_check(host: str, port: int, timeout: float) -> float | None:
    start = time.monotonic()
    try:
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(host, port), timeout=timeout
        )
        elapsed = (time.monotonic() - start) * 1000.0
        try:
            writer.close()
            await writer.wait_closed()
        except Exception:
            pass
        return elapsed
    except (asyncio.TimeoutError, ConnectionRefusedError, OSError):
        return None


async def _deep_check(proxy: Proxy, timeout: float) -> bool:
    """اختیاری: handshake واقعی MTProto با Telethon (نیازمند api_id/api_hash)."""
    api_id = os.getenv("TELEGRAM_API_ID")
    api_hash = os.getenv("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        return False
    try:
        from telethon import TelegramClient
        from telethon.network.connection import ConnectionTcpMTProxyRandomizedIntermediate
    except ImportError:
        return False
    try:
        client = TelegramClient(
            "deep_check_session",
            int(api_id),
            api_hash,
            connection=ConnectionTcpMTProxyRandomizedIntermediate,
            proxy=(proxy.host, proxy.port, proxy.secret),
            timeout=timeout,
        )
        await asyncio.wait_for(client.connect(), timeout=timeout + 2)
        ok = await client.is_user_authorized()
        await client.disconnect()
        return ok
    except Exception:
        return False


async def validate_proxies(
    proxies: list[Proxy],
    concurrency: int = 60,
    timeout: float = 4.0,
    enable_deep: bool = False,
) -> list[Proxy]:
    sem = asyncio.Semaphore(concurrency)
    alive: list[Proxy] = []

    async def check(p: Proxy):
        if not _valid_secret(p.secret):
            return
        async with sem:
            rtt = await _tcp_check(p.host, p.port, timeout)
        if rtt is None:
            return
        if enable_deep and not await _deep_check(p, timeout):
            return
        p.is_alive = True
        p.ping_ms = round(rtt, 1)
        p.last_checked = time.time()
        alive.append(p)

    await asyncio.gather(*(check(p) for p in proxies))
    alive.sort(key=lambda p: p.ping_ms or 99999)
    return alive
