"""URL configuration for auth_kit.

Include in your project's ``urls.py``::

    from django.urls import include, path

    urlpatterns = [
        path("auth/", include("auth_kit.urls")),
    ]
"""

from django.urls import path

from auth_kit.views.register import RegisterView
from auth_kit.views.login import LoginView
from auth_kit.views.forgot_password import ForgotPasswordView
from auth_kit.views.reset_password import ResetPasswordView

app_name = "auth_kit"

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("forgot-password/", ForgotPasswordView.as_view(), name="forgot-password"),
    path("reset-password/", ResetPasswordView.as_view(), name="reset-password"),
]
