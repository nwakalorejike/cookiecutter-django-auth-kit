"""JWT token generation and decoding.

All raw PyJWT calls are encapsulated here so that views and serializers
never interact with the JWT library directly.
"""

from __future__ import annotations

import datetime
from typing import Any, Dict

import jwt
from django.conf import settings

from auth_kit.exceptions import AuthenticationFailedException

_ALGORITHM = "HS256"


def _get_secret() -> str:
    """Return the JWT signing secret."""
    return getattr(settings, "AUTH_KIT_JWT_SECRET", None) or settings.SECRET_KEY


def _get_access_expiry() -> int:
    """Return access-token lifetime in seconds (default 3600 = 1 h)."""
    return int(getattr(settings, "AUTH_KIT_JWT_EXPIRY", 3600))


def _get_refresh_expiry() -> int:
    """Return refresh-token lifetime in seconds (default 7 days)."""
    return int(getattr(settings, "AUTH_KIT_JWT_REFRESH_EXPIRY", 604_800))


def generate_tokens(user: Any) -> Dict[str, str]:
    """Create an access and a refresh JWT for *user*.

    Args:
        user: A Django user instance (must have ``.pk``).

    Returns:
        ``{"access": "<token>", "refresh": "<token>"}``
    """
    now = datetime.datetime.now(tz=datetime.timezone.utc)
    secret = _get_secret()

    access_payload = {
        "user_id": user.pk,
        "type": "access",
        "iat": now,
        "exp": now + datetime.timedelta(seconds=_get_access_expiry()),
    }

    refresh_payload = {
        "user_id": user.pk,
        "type": "refresh",
        "iat": now,
        "exp": now + datetime.timedelta(seconds=_get_refresh_expiry()),
    }

    return {
        "access": jwt.encode(access_payload, secret, algorithm=_ALGORITHM),
        "refresh": jwt.encode(refresh_payload, secret, algorithm=_ALGORITHM),
    }


def decode_token(token: str) -> Dict[str, Any]:
    """Decode and validate a JWT.

    Args:
        token: The encoded JWT string.

    Returns:
        The decoded payload dictionary.

    Raises:
        AuthenticationFailedException: If the token is expired, malformed,
        or otherwise invalid.
    """
    try:
        payload = jwt.decode(token, _get_secret(), algorithms=[_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise AuthenticationFailedException("Token has expired.")
    except jwt.InvalidTokenError:
        raise AuthenticationFailedException("Invalid token.")
