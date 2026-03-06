"""OTP generation and verification via Upstash Redis."""

from __future__ import annotations

import hmac
import secrets
from typing import Optional

from django.conf import settings

from auth_kit.exceptions import InvalidOTPException, OTPExpiredException
from auth_kit.redis_client import RedisClient

# OTP Redis key prefix
_KEY_PREFIX = "auth_kit:otp"


def _get_otp_expiry() -> int:
    """Return the configured OTP TTL in seconds (default 600)."""
    return int(getattr(settings, "AUTH_KIT_OTP_EXPIRY", 600))


def _otp_key(email: str) -> str:
    """Build the Redis key for a given email."""
    return f"{_KEY_PREFIX}:{email}"


def generate_otp(email: str) -> str:
    """Generate a 6-digit OTP, store it in Redis, and return the code.

    Args:
        email: The email address to associate the OTP with.

    Returns:
        A 6-digit numeric string.
    """
    # Cryptographically secure random 6-digit code (000000–999999)
    code = f"{secrets.SystemRandom().randint(0, 999_999):06d}"

    client = RedisClient.get_client()
    client.set(_otp_key(email), code, ttl=_get_otp_expiry())

    return code


def verify_otp(email: str, code: str) -> bool:
    """Verify the OTP for *email*.

    On success the OTP is deleted from Redis and ``True`` is returned.

    Raises:
        OTPExpiredException: If no OTP exists for the email.
        InvalidOTPException: If the provided code does not match.
    """
    client = RedisClient.get_client()
    stored: Optional[str] = client.get(_otp_key(email))

    if stored is None:
        raise OTPExpiredException()

    # Constant-time comparison to prevent timing attacks
    if not hmac.compare_digest(stored.strip(), code.strip()):
        raise InvalidOTPException()

    # OTP is single-use — delete after successful verification
    client.delete(_otp_key(email))
    return True
