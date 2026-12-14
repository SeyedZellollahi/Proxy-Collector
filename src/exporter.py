from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from .models import Proxy, Stats


def export_txt(proxies: list[Proxy], path: str = "proxies.txt") -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        for proxy in proxies:
            f.write(proxy.to_tg_link() + "\n")


def export_json(proxies: list[Proxy], stats: Stats, path: str = "proxies.json") -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(proxies),
        "stats": {
            "fetched": stats.fetched,
            "unique": stats.unique,
            "alive": stats.alive,
            "dead": stats.dead,
            "cache_hits": stats.cache_hits,
        },
        "proxies": [proxy.to_dict() for proxy in proxies],
    }
    with p.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


def touch_heartbeat(path: str = "heartbeat.txt") -> None:
    """به‌روزرسانی فایل heartbeat برای جلوگیری از غیرفعال شدن workflow پس از ۶۰ روز."""
    p = Path(path)
    p.write_text(datetime.now(timezone.utc).isoformat(), encoding="utf-8")
