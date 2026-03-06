"""POST /register/ — create a new user account."""

from __future__ import annotations

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from auth_kit.serializers.register_serializer import RegisterSerializer
from auth_kit.services.jwt_service import generate_tokens


class RegisterView(APIView):
    """Create a new user and return JWT tokens."""

    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        tokens = generate_tokens(user)

        return Response(
            {
                "message": "Registration successful.",
                "user": {
                    "id": user.pk,
                    "email": user.email,
                },
                "tokens": tokens,
            },
            status=status.HTTP_201_CREATED,
        )
