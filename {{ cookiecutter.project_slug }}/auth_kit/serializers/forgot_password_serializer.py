"""Serializer for the forgot-password flow."""

from __future__ import annotations

from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class ForgotPasswordSerializer(serializers.Serializer):
    """Accepts an email address for OTP generation.

    For security, validation always succeeds even if the email is not
    registered — the view decides whether to send an OTP based on the
    ``user`` attribute.

    Fields:
        email: The email address to send the OTP to.
    """

    email = serializers.EmailField()

    def validate_email(self, value: str) -> str:
        return value.lower()

    def validate(self, attrs: dict) -> dict:
        """Attach the user object (or ``None``) silently."""
        try:
            attrs["user"] = User.objects.get(email=attrs["email"])
        except User.DoesNotExist:
            attrs["user"] = None
        return attrs
