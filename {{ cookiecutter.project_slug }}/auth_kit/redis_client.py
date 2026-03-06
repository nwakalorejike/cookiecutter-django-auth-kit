"""Upstash Redis REST client wrapper for auth_kit.

Reads ``UPSTASH_REDIS_REST_URL`` and ``UPSTASH_REDIS_REST_TOKEN`` from
Django settings and exposes a minimal ``set / get / delete`` interface.
"""

from __future__ import annotations

from typing import Optional

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from upstash_redis import Redis


def _get_setting(name: str) -> str:
    """Return a required Django setting or raise ``ImproperlyConfigured``."""
    value = getattr(settings, name, None)
    if not value:
        raise ImproperlyConfigured(
            f"auth_kit requires '{name}' to be set in your Django settings."
        )
    return value


class RedisClient:
    """Thin wrapper around the Upstash Redis REST client."""

    _instance: Optional["RedisClient"] = None

    def __init__(self) -> None:
        url = _get_setting("UPSTASH_REDIS_REST_URL")
        token = _get_setting("UPSTASH_REDIS_REST_TOKEN")
        self._redis = Redis(url=url, token=token)

    # -- public API -----------------------------------------------------------

    def set(self, key: str, value: str, ttl: int) -> None:
        """Store *value* under *key* with a TTL in seconds."""
        self._redis.set(key, value, ex=ttl)

    def get(self, key: str) -> Optional[str]:
        """Return the value for *key*, or ``None`` if it does not exist."""
        result = self._redis.get(key)
        if result is None:
            return None
        return str(result)

    def delete(self, key: str) -> None:
        """Delete *key* from Redis."""
        self._redis.delete(key)

    # -- singleton accessor ---------------------------------------------------

    @classmethod
    def get_client(cls) -> "RedisClient":
        """Return a module-level singleton ``RedisClient`` instance."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
