"""Custom exceptions for auth_kit.

All exceptions extend DRF's APIException so they are automatically
rendered as clean JSON error responses by the framework.
"""

from rest_framework.exceptions import APIException
from rest_framework import status


class InvalidOTPException(APIException):
    """Raised when the provided OTP code does not match."""

    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = "The OTP code provided is invalid."
    default_code = "invalid_otp"


class OTPExpiredException(APIException):
    """Raised when the OTP has expired or was never generated."""

    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = "The OTP code has expired. Please request a new one."
    default_code = "otp_expired"


class AuthenticationFailedException(APIException):
    """Raised when login credentials are invalid."""

    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = "Invalid email or password."
    default_code = "authentication_failed"
