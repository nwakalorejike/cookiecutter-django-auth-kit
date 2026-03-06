# new project

A Django project with JWT authentication, OTP-based password reset, and Upstash Redis integration.

## Features

- **User Registration** — with email uniqueness and Django password validators
- **Login** — credential authentication with JWT access + refresh tokens
- **Forgot Password** — OTP generation, Redis storage, email delivery
- **Reset Password** — OTP verification and password update
- **Security** — constant-time OTP comparison, single-use OTPs, no email enumeration

## Quick Start

### 1. Install Dependencies

```bash
pip install -e .
```

### 2. Configure Settings

Update `config/settings.py` with your Upstash Redis credentials:

```python
UPSTASH_REDIS_REST_URL = "https://your-instance.upstash.io"
UPSTASH_REDIS_REST_TOKEN = "your-token"
```

### 3. Run Migrations

```bash
python manage.py migrate
```

### 4. Start the Server

```bash
python manage.py runserver
```

## API Endpoints

| Method | URL                    | Description              |
|--------|------------------------|--------------------------|
| POST   | `/register/`           | Create a new account     |
| POST   | `/login/`              | Login and receive JWTs   |
| POST   | `/forgot-password/`    | Request a password-reset OTP |
| POST   | `/reset-password/`     | Verify OTP and set new password |

---

### POST `/register/`

Create a new user account and receive JWT tokens.

**Request:**

```json
{
    "email": "user@example.com",
    "password": "SecurePass123!",
    "confirm_password": "SecurePass123!"
}
```

**Success Response** — `201 Created`:

```json
{
    "message": "Registration successful.",
    "user": {
        "id": 1,
        "email": "user@example.com"
    },
    "tokens": {
        "access": "<jwt_access_token>",
        "refresh": "<jwt_refresh_token>"
    }
}
```

**Error Responses:**

`400 Bad Request` — Email already registered:

```json
{
    "email": ["A user with this email already exists."]
}
```

`400 Bad Request` — Passwords don't match:

```json
{
    "confirm_password": ["Passwords do not match."]
}
```

`400 Bad Request` — Weak password:

```json
{
    "non_field_errors": [
        "This password is too common.",
        "This password is entirely numeric."
    ]
}
```

`400 Bad Request` — Missing or invalid fields:

```json
{
    "email": ["This field is required."],
    "password": ["This field is required."],
    "confirm_password": ["This field is required."]
}
```

---

### POST `/login/`

Authenticate with email and password, receive JWT tokens.

**Request:**

```json
{
    "email": "user@example.com",
    "password": "SecurePass123!"
}
```

**Success Response** — `200 OK`:

```json
{
    "message": "Login successful.",
    "tokens": {
        "access": "<jwt_access_token>",
        "refresh": "<jwt_refresh_token>"
    }
}
```

**Error Responses:**

`401 Unauthorized` — Invalid credentials:

```json
{
    "detail": "Invalid email or password.",
    "code": "authentication_failed"
}
```

`401 Unauthorized` — Deactivated account:

```json
{
    "detail": "This account has been deactivated.",
    "code": "authentication_failed"
}
```

`400 Bad Request` — Missing fields:

```json
{
    "email": ["This field is required."],
    "password": ["This field is required."]
}
```

---

### POST `/forgot-password/`

Request a password-reset OTP. For security, the response is always the same whether or not the email exists (prevents email enumeration).

**Request:**

```json
{
    "email": "user@example.com"
}
```

**Success Response** — `200 OK` (always returned):

```json
{
    "message": "If an account with that email exists, an OTP has been sent to your inbox."
}
```

**Error Responses:**

`400 Bad Request` — Invalid email format:

```json
{
    "email": ["Enter a valid email address."]
}
```

---

### POST `/reset-password/`

Verify the OTP and set a new password.

**Request:**

```json
{
    "email": "user@example.com",
    "otp": "123456",
    "new_password": "NewSecurePass456!",
    "confirm_new_password": "NewSecurePass456!"
}
```

**Success Response** — `200 OK`:

```json
{
    "message": "Password has been reset successfully."
}
```

**Error Responses:**

`400 Bad Request` — Invalid OTP:

```json
{
    "detail": "The OTP code provided is invalid.",
    "code": "invalid_otp"
}
```

`400 Bad Request` — Expired OTP:

```json
{
    "detail": "The OTP code has expired. Please request a new one.",
    "code": "otp_expired"
}
```

`400 Bad Request` — Passwords don't match:

```json
{
    "confirm_new_password": ["Passwords do not match."]
}
```

`400 Bad Request` — Weak password:

```json
{
    "non_field_errors": [
        "This password is too common.",
        "This password is entirely numeric."
    ]
}
```

`400 Bad Request` — Email not found:

```json
{
    "email": ["No account found with this email."]
}
```

`400 Bad Request` — Missing or invalid fields:

```json
{
    "email": ["This field is required."],
    "otp": ["This field is required."],
    "new_password": ["This field is required."],
    "confirm_new_password": ["This field is required."]
}
```

## Architecture

```
auth_kit/
├── __init__.py
├── apps.py
├── models.py           # Empty — uses host project's User model
├── urls.py
├── exceptions.py
├── redis_client.py
├── services/
│   ├── otp_service.py
│   └── jwt_service.py
├── serializers/
│   ├── register_serializer.py
│   ├── login_serializer.py
│   ├── forgot_password_serializer.py
│   └── reset_password_serializer.py
├── views/
│   ├── register.py
│   ├── login.py
│   ├── forgot_password.py
│   └── reset_password.py
└── utils/
    └── send_email.py
```

**Design:** Views → Serializers → Services. No business logic in views; no raw Redis/JWT calls outside the service layer.

## Custom User Model

`auth_kit` does **not** define its own User model. It uses `get_user_model()` everywhere, so it works seamlessly with Django's default `auth.User` or any custom user model you define via `AUTH_USER_MODEL`.

## License

MIT
