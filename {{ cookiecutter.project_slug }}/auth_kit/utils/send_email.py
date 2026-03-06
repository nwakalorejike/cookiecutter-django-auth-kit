"""Email utility for sending OTP codes.

Uses Django's built-in ``send_mail`` so that the host project's email
backend configuration (SMTP, SES, console, etc.) is respected.
"""

from __future__ import annotations

from django.conf import settings
from django.core.mail import send_mail


def send_otp_email(email: str, otp: str) -> None:
    """Send a password-reset OTP to *email*.

    Args:
        email: Recipient email address.
        otp: The 6-digit OTP code.
    """
    subject = "Your Password Reset Code"

    message = (
        f"Hello,\n\n"
        f"Your one-time password (OTP) for resetting your password is:\n\n"
        f"    {otp}\n\n"
        f"This code is valid for "
        f"{getattr(settings, 'AUTH_KIT_OTP_EXPIRY', 600) // 60} minutes.\n\n"
        f"If you did not request a password reset, please ignore this email.\n\n"
        f"— {getattr(settings, 'AUTH_KIT_APP_NAME', 'Auth Kit')}"
    )

    from_email: str = getattr(settings, "DEFAULT_FROM_EMAIL", "noreply@example.com")

    send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=[email],
        fail_silently=False,
    )
