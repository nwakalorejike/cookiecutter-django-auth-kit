"""Serializer for user login."""

from __future__ import annotations

from django.contrib.auth import authenticate
from rest_framework import serializers

from auth_kit.exceptions import AuthenticationFailedException


class LoginSerializer(serializers.Serializer):
    """Validates login credentials and returns the authenticated user.

    Fields:
        email: The user's email address.
        password: The user's password.
    """

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs: dict) -> dict:
        """Authenticate the user against Django's auth backend."""
        email = attrs["email"].lower()
        password = attrs["password"]

        user = authenticate(
            request=self.context.get("request"),
            username=email,
            password=password,
        )

        if user is None:
            raise AuthenticationFailedException()

        if not user.is_active:
            raise AuthenticationFailedException("This account has been deactivated.")

        attrs["user"] = user
        return attrs
