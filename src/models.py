from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import time


@dataclass(slots=True)
class Proxy:
    host: str
    port: int
    secret: str
    source: str = "unknown"
    last_checked: float | None = None
    ping_ms: float | None = None
    is_alive: bool = False

    def key(self) -> str:
        return f"{self.host}:{self.port}"

    def full_key(self) -> str:
        return f"{self.host}:{self.port}:{self.secret}"

    def to_tg_link(self) -> str:
        return f"tg://proxy?server={self.host}&port={self.port}&secret={self.secret}"

    def to_https_link(self) -> str:
        return f"https://t.me/proxy?server={self.host}&port={self.port}&secret={self.secret}"

    def to_dict(self) -> dict:
        return {
            "host": self.host,
            "port": self.port,
            "secret": self.secret,
            "link": self.to_tg_link(),
            "ping_ms": round(self.ping_ms, 1) if self.ping_ms is not None else None,
            "fake_tls": self.secret.lower().startswith("ee"),
            "source": self.source,
            "last_checked": (
                datetime.fromtimestamp(self.last_checked, tz=timezone.utc).isoformat()
                if self.last_checked
                else None
            ),
        }


@dataclass(slots=True)
class Stats:
    fetched: int = 0
    unique: int = 0
    alive: int = 0
    dead: int = 0
    cache_hits: int = 0
    started_at: float = field(default_factory=time.time)

    def summary(self) -> str:
        elapsed = time.time() - self.started_at
        return (
            f"fetched={self.fetched} unique={self.unique} "
            f"alive={self.alive} dead={self.dead} "
            f"cache_hits={self.cache_hits} elapsed={elapsed:.1f}s"
        )
