<p align="center">
  <h1 align="center">🔐 Cookiecutter Django Auth Kit</h1>
  <p align="center">
    A production-grade Cookiecutter template that generates a fully configured<br/>
    Django REST Framework project with JWT authentication, OTP-based password reset,<br/>
    and Upstash Redis integration — in a single command.
  </p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django 6.0" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License" />
  <img src="https://img.shields.io/badge/DRF-3.16-A30000?style=for-the-badge" alt="DRF" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
</p>

---

## 🧠 The Problem This Solves

Every new Django project starts with the same grind: wire up a custom user model, configure JWT tokens, build OTP flows, integrate a cache backend, set up Docker, write CI pipelines… **boilerplate fatigue is real.**

**Cookiecutter Django Auth Kit** eliminates that overhead entirely. It generates a clean, opinionated project that follows a **Service-Oriented Architecture (SOA)** — keeping business logic in dedicated service classes, away from views and serializers. The result is a codebase that is testable, maintainable, and production-ready from minute one.

---

## ⚙️ Technical Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Framework** | Django 4.2 + Django REST Framework | Web framework & API layer |
| **Authentication** | PyJWT | Stateless JWT access & refresh tokens |
| **OTP Storage** | Upstash Redis REST API | Serverless, stateless OTP storage (no local Redis required) |
| **Database** | PostgreSQL 16 | Production-grade relational database |
| **Containerization** | Docker & Docker Compose | Multi-stage builds, non-root user, one-command deployment |
| **CI/CD** | GitHub Actions | Automated template validation on every push |
| **Email** | Django SMTP Backend | OTP delivery via configurable email provider |

---

## 📐 Architecture

The generated project enforces a **clean layered architecture** where each component has a single responsibility:

```mermaid
graph LR
    A["🌐 Client"] -->|"HTTP Request"| B["🎯 View"]
    B -->|"Validates Input"| C["📋 Serializer"]
    C -->|"Business Logic"| D["⚙️ Service Layer"]
    D -->|"OTP Storage"| E["🔴 Upstash Redis"]
    D -->|"User Data"| F["🐘 PostgreSQL"]
    D -->|"Token Issuance"| G["🔑 JWT Service"]
    G -->|"Access + Refresh Tokens"| A
```

### Generated API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/register/` | Create a new user account |
| `POST` | `/login/` | Authenticate and receive JWT tokens |
| `POST` | `/forgot-password/` | Request an OTP sent via email |
| `POST` | `/reset-password/` | Verify OTP and set a new password |

### Generated Project Structure

```
your_project/
├── config/                  # Django project configuration
│   ├── settings.py          # All settings (Redis, JWT, Email, DB)
│   ├── urls.py              # Root URL routing
│   ├── wsgi.py              # WSGI entry point (Gunicorn target)
│   └── requirements.txt     # Pinned dependencies
├── auth_kit/                # Authentication application
│   ├── models.py            # Custom user model
│   ├── serializers/         # DRF serializers (register, login, OTP)
│   ├── services/            # Business logic (JWT, OTP services)
│   ├── views/               # API views (thin controllers)
│   ├── utils/               # Shared utilities
│   ├── exceptions.py        # Custom exception classes
│   └── redis_client.py      # Upstash Redis REST client
├── Dockerfile               # Multi-stage production build
├── docker-compose.yml       # Web + Postgres orchestration
├── .env.example             # Environment variable template
└── manage.py                # Django management command
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [Cookiecutter](https://cookiecutter.readthedocs.io/) installed globally
- An [Upstash Redis](https://upstash.com/) database (free tier works)

### 1. Install Cookiecutter

```bash
pip install cookiecutter
```

### 2. Generate Your Project

```bash
cookiecutter https://github.com/nwakalorejike/cookiecutter-django-auth-kit
```

You will be prompted for:

| Prompt | Description | Default |
|--------|-------------|---------|
| `project_name` | Human-readable project name | `JWT Auth Django Package` |
| `author_name` | Your name | `Ejike Divine` |
| `email` | Contact email | `divinenwakalor80@gmail.com` |
| `upstash_redis_url` | Your Upstash REST endpoint | `https://your-instance.upstash.io` |
| `upstash_redis_token` | Your Upstash REST token | `your-upstash-rest-token` |

### 3. Enter the Project & Install Dependencies

```bash
cd your_project_name
python -m venv venv && source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r config/requirements.txt
```

### 4. Run Migrations & Start the Server

```bash
python manage.py migrate
python manage.py runserver
```

Your API is now live at `http://127.0.0.1:8000/` 🎉

---

## 🔄 How the Generation Flow Works

```mermaid
graph TD
    A["Run cookiecutter command"] --> B["Enter project name & Upstash credentials"]
    B --> C["Cookiecutter renders all templates"]
    C --> D["Post-Generation Hook executes"]
    D --> E["Generates cryptographic SECRET_KEY"]
    E --> F["Injects SECRET_KEY into config/settings.py"]
    F --> G["✅ Project ready — no manual config needed"]
```

The **post-generation hook** (`hooks/post_gen_project.py`) runs automatically after scaffolding. It generates a 50-character cryptographically secure `SECRET_KEY` using Python's `secrets` module and writes it directly into `config/settings.py` — so you never deploy with a placeholder key.

---

## 🐳 Docker Deployment

The generated project includes a production-ready Docker setup:

```bash
# Copy the environment template and fill in your values
cp .env.example .env

# Build and launch the full stack (Django + Postgres)
docker-compose up --build
```

| Feature | Detail |
|---------|--------|
| **Multi-stage build** | Keeps the final image small (~120 MB) |
| **Non-root user** | Runs as a dedicated `django` system user |
| **Gunicorn** | 3 workers, 120s timeout, binds to `0.0.0.0:8000` |
| **PostgreSQL 16** | Alpine-based, persistent named volume |
| **Env forwarding** | Upstash credentials passed from host `.env` |

---

## ✅ CI/CD Verification

Every push to the `main` branch triggers a **GitHub Actions workflow** that validates the template end-to-end:

```
Generate project → Install dependencies → Run manage.py check → Clean up
```

This ensures that any change to the template **never produces a broken project**. The workflow:

1. Sets up Python 3.12 on `ubuntu-latest`
2. Installs `cookiecutter` and generates a test project with default values
3. Installs the generated `requirements.txt`
4. Runs `python manage.py check --fail-level WARNING`
5. Cleans up the generated directory

> The CI pipeline lives at `.github/workflows/test-template.yml`.

---

## 📄 License

This project is licensed under the **MIT License** — you are free to use, modify, and distribute it.

---

<p align="center">
  Built with 🛠️ by <strong>Ejike Divine</strong>
</p>
