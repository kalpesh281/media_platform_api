# Media Platform API

A FastAPI backend for a media platform — user authentication with JWT, image/video
uploads, and a PostgreSQL-backed data layer via SQLAlchemy.

## Tech Stack

| Layer            | Choice                                   |
| ---------------- | ---------------------------------------- |
| Web framework    | [FastAPI](https://fastapi.tiangolo.com/) |
| ASGI server      | Uvicorn                                  |
| ORM              | SQLAlchemy 2.0                           |
| Database         | PostgreSQL (via `psycopg2`)              |
| Settings         | pydantic-settings (`.env`)               |
| Auth             | JWT (`python-jose`) + password hashing (`passlib` / `bcrypt`) |
| CLI              | Typer                                    |

> **Python 3.9** — the project's annotations rely on `from __future__ import annotations`
> for `X | Y` union syntax, so it runs on 3.9. Python 3.10+ also works.

## Project Structure

```
api/
├── main.py              # FastAPI app entrypoint (root + /health routes)
├── requirements.txt
├── .env                 # local config (gitignored) — copy from .env.example
├── media/               # uploaded files (gitignored content)
│   ├── images/
│   └── videos/
├── app/
│   ├── core/
│   │   ├── config.py    # Settings loaded from .env
│   │   ├── database.py  # SQLAlchemy engine, session, Base, get_db()
│   │   └── security.py  # password hashing + JWT create/decode
│   ├── api/routes/      # API route modules
│   ├── crud/            # database access functions
│   ├── models/          # SQLAlchemy ORM models
│   ├── schemas/         # Pydantic request/response schemas
│   ├── services/        # business logic
│   └── cli/             # Typer CLI commands
└── tests/
```

## Setup

### 1. Prerequisites

- Python 3.9+
- A running PostgreSQL instance

### 2. Create a virtual environment & install dependencies

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

> **Note:** authentication needs three packages that are not yet pinned in
> `requirements.txt`. Until they are added, install them manually:
>
> ```bash
> pip install "python-jose[cryptography]" "passlib[bcrypt]" "bcrypt==4.0.1"
> ```
>
> `bcrypt` must be pinned to `4.0.1` — passlib 1.7.4 is incompatible with bcrypt ≥ 4.1.

### 3. Configure environment

```bash
cp .env.example .env
```

Then edit `.env` and set at least:

- `DATABASE_URL` — your PostgreSQL connection string
- `SECRET_KEY` — a strong random value:
  ```bash
  python -c "import secrets; print(secrets.token_hex(32))"
  ```

### 4. Create database tables

```bash
python -c "from app.core.database import create_all_tables; create_all_tables()"
```

## Running

```bash
uvicorn main:app --reload
```

The API is then available at:

- App root: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Interactive docs (Swagger): http://127.0.0.1:8000/docs
- Alternative docs (ReDoc): http://127.0.0.1:8000/redoc

## Configuration

All settings are loaded from `.env` (see `app/core/config.py`):

| Variable                      | Default              | Description                              |
| ----------------------------- | -------------------- | ---------------------------------------- |
| `DATABASE_URL`                | —                    | PostgreSQL connection string (required)  |
| `SECRET_KEY`                  | —                    | JWT signing key (required)               |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `60`                 | Access token lifetime                    |
| `ALGORITHM`                   | `HS256`              | JWT signing algorithm                    |
| `PROJECT_NAME`                | `Media Platform API` | App name                                 |
| `DEBUG`                       | `false`              | When true, logs SQL                      |
| `MEDIA_ROOT`                  | `media`              | Upload storage directory                 |
| `MAX_IMAGE_MB`                | `5`                  | Max image upload size (MB)               |
| `MAX_VIDEO_MB`                | `100`                | Max video upload size (MB)               |

## Testing

```bash
pytest
```

## Security Notes

- `.env` is gitignored — never commit real secrets. Share config via `.env.example`.
- Always set a unique, random `SECRET_KEY` per environment.
