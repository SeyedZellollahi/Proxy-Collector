from __future__ import annotations

import asyncio
import time
from datetime import datetime, timezone

from .config import load_cache, load_config, save_cache
from .exporter import export_json, export_txt, touch_heartbeat
from .models import Proxy, Stats
from .sources import collect_all
from .validator import validate_proxies


def _dedupe(proxies: list[Proxy]) -> list[Proxy]:
    seen: dict[str, Proxy] = {}
    for p in proxies:
        seen.setdefault(p.full_key(), p)
    return list(seen.values())


def _split_by_cache(
    unique: list[Proxy], cache: dict, max_age_hours: float
) -> tuple[list[Proxy], list[Proxy]]:
    """Return (still_fresh_from_cache, need_checking)."""
    now = time.time()
    max_age = max_age_hours * 3600
    fresh: list[Proxy] = []
    to_check: list[Proxy] = []
    for p in unique:
        entry = cache.get(p.full_key())
        if entry and (now - entry.get("last_checked", 0)) < max_age:
            p.ping_ms = entry.get("ping_ms")
            p.last_checked = entry["last_checked"]
            p.is_alive = True
            fresh.append(p)
        else:
            to_check.append(p)
    return fresh, to_check


def _update_cache(
    new_alive: list[Proxy], cache: dict, max_age_hours: float
) -> dict:
    now = time.time()
    max_age = max_age_hours * 3600
    for p in new_alive:
        cache[p.full_key()] = {
            "host": p.host,
            "port": p.port,
            "secret": p.secret,
            "ping_ms": p.ping_ms,
            "last_checked": p.last_checked or now,
            "source": p.source,
        }
    # prune stale entries older than 2x max_age
    return {
        k: v
        for k, v in cache.items()
        if v.get("last_checked") and (now - v["last_checked"]) < max_age * 2
    }


async def async_main() -> Stats:
    stats = Stats()
    config = load_config()
    settings = config.get("settings", {})

    max_age_hours = float(settings.get("max_age_hours", 24))
    concurrency = int(settings.get("max_concurrent_checks", 60))
    tcp_timeout = float(settings.get("tcp_timeout", 4))
    enable_deep = bool(settings.get("enable_deep_validation", False))

    print(f"[main] start at {datetime.now(timezone.utc).isoformat()}")

    raw = await collect_all(config)
    stats.fetched = len(raw)
    print(f"[main] fetched {stats.fetched} proxies (raw)")

    unique = _dedupe(raw)
    stats.unique = len(unique)
    print(f"[main] unique proxies: {stats.unique}")

    cache = load_cache()
    fresh_from_cache, to_check = _split_by_cache(unique, cache, max_age_hours)
    stats.cache_hits = len(fresh_from_cache)
    print(f"[main] cache hits: {stats.cache_hits}, to check: {len(to_check)}")

    newly_alive = await validate_proxies(
        to_check,
        concurrency=concurrency,
        timeout=tcp_timeout,
        enable_deep=enable_deep,
    )

    all_alive = _dedupe(fresh_from_cache + newly_alive)
    all_alive.sort(key=lambda p: p.ping_ms or 99999)

    stats.alive = len(all_alive)
    stats.dead = stats.unique - stats.alive
    print(f"[main] alive: {stats.alive}, dead: {stats.dead}")

    export_txt(all_alive, "proxies.txt")
    export_json(all_alive, stats, "proxies.json")

    new_cache = _update_cache(newly_alive, cache, max_age_hours)
    save_cache(new_cache)

    touch_heartbeat("heartbeat.txt")

    print(f"[main] done. {stats.summary()}")
    return stats


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
