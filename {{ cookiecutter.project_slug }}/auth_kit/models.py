"""auth_kit models.

This package does **not** define its own User model.  It works with
whatever model is pointed to by ``settings.AUTH_USER_MODEL`` (accessed
via ``django.contrib.auth.get_user_model()``).

If your project needs a custom User model, define it in your own app
and set ``AUTH_USER_MODEL`` in settings — auth_kit will use it
automatically.
"""
