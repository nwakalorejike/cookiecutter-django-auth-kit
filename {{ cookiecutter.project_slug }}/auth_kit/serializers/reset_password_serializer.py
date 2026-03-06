"""Serializer for OTP-based password reset."""

from __future__ import annotations

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from auth_kit.services.otp_service import verify_otp

User = get_user_model()


class ResetPasswordSerializer(serializers.Serializer):
    """Validates the OTP and new password, then updates the user's password.

    Fields:
        email: The user's email address.
        otp: The 6-digit OTP received via email.
        new_password: The desired new password.
        confirm_new_password: Must match *new_password*.
    """

    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6, min_length=6)
    new_password = serializers.CharField(write_only=True, min_length=8)
    confirm_new_password = serializers.CharField(write_only=True, min_length=8)

    def validate_email(self, value: str) -> str:
        return value.lower()

    def validate(self, attrs: dict) -> dict:
        """Verify OTP, password match, and password strength."""
        # Password confirmation
        if attrs["new_password"] != attrs["confirm_new_password"]:
            raise serializers.ValidationError(
                {"confirm_new_password": "Passwords do not match."}
            )

        # Django password validators
        validate_password(attrs["new_password"])

        # OTP verification (raises InvalidOTPException / OTPExpiredException)
        verify_otp(attrs["email"], attrs["otp"])

        return attrs

    def save(self, **kwargs) -> None:  # type: ignore[override]
        """Set the new password on the user account."""
        email = self.validated_data["email"]
        new_password = self.validated_data["new_password"]

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                {"email": "No account found with this email."}
            )

        user.set_password(new_password)
        user.save(update_fields=["password"])
