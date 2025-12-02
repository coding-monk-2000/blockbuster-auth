# BlockerBuster Auth Server

A FastAPI-based authentication server with JWT token support.

## Features

- User registration and login
- JWT token authentication
- SQLite database
- Password hashing (SHA256)
- CORS support
- Comprehensive test suite

## Setup

1. **Create virtual environment:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**

   ```bash
   cp .env.example .env
   # Edit .env and set your SECRET_KEY
   ```

4. **Seed database (optional):**
   ```bash
   python seed_data.py
   ```

## Running the Server

```bash
python main.py
```

Server will start at `http://localhost:8000`

## API Documentation

Interactive API docs available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Endpoints

### Health Check

- `GET /health/` - Check server status

### Authentication

- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Users

- `GET /users/` - List all users

## Testing

Run tests:

```bash
python -m pytest
```

Run with coverage:

```bash
python -m pytest --cov=.
```

## Project Structure

```
├── main.py              # FastAPI app entry point
├── database.py          # Database configuration
├── seed_data.py         # Database seeding script
├── models/              # SQLAlchemy models
│   └── user.py
├── routes/              # API routes
│   ├── auth.py
│   └── health.py
├── schemas/             # Pydantic schemas
│   └── auth.py
├── utils/               # Utility functions
│   └── security.py
└── tests/               # Test suite
    ├── conftest.py
    ├── test_auth.py
    └── test_health.py
```

## Security Notes

- Change `SECRET_KEY` in production
- Use stronger password hashing (bcrypt) for production
- Enable HTTPS in production
- Set appropriate CORS origins

## License

MIT
