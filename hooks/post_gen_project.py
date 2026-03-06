"""Post-generation hook for cookiecutter-django-auth-kit.

Automatically generates a cryptographically secure Django SECRET_KEY
and writes it into config/settings.py.
"""

import os
import secrets
import string

SETTINGS_FILE = os.path.join("config", "settings.py")

PLACEHOLDER = '"CHANGEME-secret-key"'


def generate_secret_key(length: int = 50) -> str:
    """Return a random string suitable for use as a Django SECRET_KEY."""
    chars = string.ascii_letters + string.digits + string.punctuation
    # Filter out characters that could break Python string literals
    safe_chars = [c for c in chars if c not in ('"', "'", "\\")]
    return "".join(secrets.choice(safe_chars) for _ in range(length))


def replace_placeholder_in_settings() -> None:
    """Read settings.py, replace the SECRET_KEY placeholder, and save."""
    with open(SETTINGS_FILE, "r", encoding="utf-8") as fh:
        content = fh.read()

    new_key = generate_secret_key()
    content = content.replace(PLACEHOLDER, f'"{new_key}"')

    with open(SETTINGS_FILE, "w", encoding="utf-8") as fh:
        fh.write(content)


def main() -> None:
    replace_placeholder_in_settings()

    print()
    print("=" * 60)
    print("  ✅  Setup Complete!")
    print("=" * 60)
    print()
    print("  Your project '{{ cookiecutter.project_name }}' is ready.")
    print()
    print("  Next steps:")
    print("    1. cd {{ cookiecutter.project_slug }}")
    print("    2. python -m venv venv && venv\\Scripts\\activate  (or source venv/bin/activate)")
    print("    3. pip install -r requirements.txt  (or pip install -e .)")
    print("    4. Update config/settings.py with your Upstash Redis credentials")
    print("    5. python manage.py migrate")
    print("    6. python manage.py runserver")
    print()
    print("  A unique SECRET_KEY has been generated for you.")
    print("=" * 60)
    print()


if __name__ == "__main__":
    main()

main()
