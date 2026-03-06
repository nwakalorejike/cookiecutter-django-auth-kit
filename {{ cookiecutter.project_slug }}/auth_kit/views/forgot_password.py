"""POST /forgot-password/ — generate an OTP and email it to the user."""

from __future__ import annotations

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from auth_kit.serializers.forgot_password_serializer import ForgotPasswordSerializer
from auth_kit.services.otp_service import generate_otp
from auth_kit.utils.send_email import send_otp_email


class ForgotPasswordView(APIView):
    """Generate an OTP and email it for password-reset verification."""

    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email: str = serializer.validated_data["email"]
        user = serializer.validated_data["user"]

        # Only generate + send if the user actually exists (but always
        # return the same success message to avoid email enumeration).
        if user is not None:
            otp = generate_otp(email)
            send_otp_email(email, otp)

        return Response(
            {
                "message": (
                    "If an account with that email exists, "
                    "an OTP has been sent to your inbox."
                ),
            },
            status=status.HTTP_200_OK,
        )
