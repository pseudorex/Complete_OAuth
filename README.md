# Complete OAuth

A FastAPI authentication backend supporting username/password registration, email verification, JWT-based auth, Redis-backed session/key exchange, Google & GitHub OAuth 2.0 login, and Cloudinary profile image uploads.

> **Status:** Early open-source project — contributions are welcome! Check the [open issues](https://github.com/pseudorex/Complete_OAuth/issues) for bugs, security improvements, and enhancements to pick up.

## Tech Stack

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/)
- **Database & ORM:** PostgreSQL + [SQLAlchemy](https://www.sqlalchemy.org/)
- **Migrations:** [Alembic](https://alembic.sqlalchemy.org/)
- **Cache / Token Store:** [Redis](https://redis.io/)
- **OAuth 2.0:** [Authlib](https://docs.authlib.org/) (Google & GitHub)
- **Auth & Security:** `python-jose` (JWT), `passlib[bcrypt]` (password hashing), `itsdangerous` (session middleware)
- **Media Storage:** [Cloudinary](https://cloudinary.com/) (OAuth avatar upload)
- **Email:** SMTP SSL (`smtplib` with Gmail)

## Project Structure

```text
Complete_OAuth/
├── .env.example
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── requirements.txt
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── pull_request_template.md
└── app/
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    ├── alembic.ini
    ├── cloudinary_config.py
    ├── database.py
    ├── main.py
    ├── models.py
    ├── oauth_config.py
    ├── redis_client.py
    └── routers/
        ├── email_utils.py
        └── auth/
            ├── config.py
            ├── email_service.py
            ├── hashing.py
            ├── jwt_utils.py
            ├── oauth2.py
            ├── routes.py
            ├── schemas.py
            └── service.py
```

## Prerequisites

- Python 3.10+
- PostgreSQL
- Redis
- Optional (for full flow testing):
  - Google Cloud OAuth 2.0 credentials
  - GitHub OAuth App credentials
  - Cloudinary account
  - Gmail account with an App Password (for email verification)

## Local Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/pseudorex/Complete_OAuth.git
   cd Complete_OAuth
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Copy `.env.example` to `.env` inside the `app/` directory (or at the repository root — `python-dotenv` searches upward from the current working directory):

   ```bash
   cp .env.example .env
   ```

   Fill in the values below:

   | Variable | Description | Default / Example |
   | --- | --- | --- |
   | `DATABASE_URL` | PostgreSQL connection URL (**required**) | `postgresql://postgres:your_password@localhost:5432/auth_db` |
   | `SECRET_KEY` | Secret key used to sign/verify JWTs (**required**) | Long random string |
   | `ALGORITHM` | JWT signing algorithm | `HS256` |
   | `SESSION_SECRET_KEY` | Secret key for Starlette `SessionMiddleware` (**required**) | Long random string |
   | `CORS_ORIGINS` | Comma-separated list of allowed CORS origins | `http://localhost:3000,http://localhost:5173` |
   | `REDIS_HOST` | Redis server hostname | `localhost` |
   | `REDIS_PORT` | Redis server port | `6379` |
   | `REDIRECT_URI` | OAuth callback URL (**required**) | `http://localhost:8000/auth/callback` |
   | `GOOGLE_CLIENT_ID` | Google OAuth client ID | — |
   | `GOOGLE_CLIENT_SECRET` | Google OAuth client secret | — |
   | `GITHUB_CLIENT_ID` | GitHub OAuth client ID | — |
   | `GITHUB_CLIENT_SECRET` | GitHub OAuth client secret | — |
   | `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name | — |
   | `CLOUDINARY_API_KEY` | Cloudinary API key | — |
   | `CLOUDINARY_API_SECRET` | Cloudinary API secret | — |
   | `EMAIL_FROM` | Sender email address for Gmail SMTP | `your-email@gmail.com` |
   | `EMAIL_PASSWORD` | Gmail App Password | — |

## Running Locally

Start PostgreSQL and Redis, then run Uvicorn from inside the `app/` directory (modules inside `app/` use local imports such as `from database import engine`):

```bash
cd app
uvicorn main:app --reload
```

- API base URL: `http://localhost:8000`
- Interactive Swagger docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Alembic Migrations

Run Alembic commands from inside the `app/` directory (where `alembic.ini` is located):

```bash
cd app

# Apply all migrations
alembic upgrade head

# Create a new migration after changing models.py
alembic revision --autogenerate -m "describe your change"

# Roll back the last migration
alembic downgrade -1
```

Make sure `DATABASE_URL` is set in your environment or `.env` file before running migrations.

## API Endpoints

| Method | Path | Description | Auth Required |
| --- | --- | --- | --- |
| `GET` | `/healthy` | Health check endpoint | No |
| `POST` | `/auth/register` | Register a new user and send a verification email | No |
| `POST` | `/auth/token` | Authenticate with username/password (OAuth2 form) | No |
| `GET` | `/auth/verify-email?token=...` | Verify a user's email address using a JWT token | No |
| `GET` | `/auth/google` | Redirect to Google OAuth 2.0 login | No |
| `GET` | `/auth/github` | Redirect to GitHub OAuth 2.0 login | No |
| `GET` / `POST` | `/auth/callback` | Handle OAuth provider callback and issue a one-time Redis key | No |
| `GET` | `/auth/getJwt?key=...` | Exchange the one-time Redis key for the JWT and user info | No |
| `POST` | `/auth/logout` | Log out the currently authenticated user | Yes (Bearer) |

## Contributing

Contributions of all kinds are welcome — bug fixes, security improvements, tests, and documentation! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md) before opening a pull request.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
