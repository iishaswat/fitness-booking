# Fitness Booking API

A simple FastAPI backend for booking fitness classes with user authentication, class scheduling, and booking management.

## Features

- User signup and login with JWT access tokens
- Create and list upcoming fitness classes
- Book a class and view current user bookings
- SQLite database persistence with SQLAlchemy ORM
- Built-in API docs via Swagger UI

## Tech stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT authentication (`python-jose`)
- Password hashing with `passlib`

## Requirements

Install the dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

## Run the application

Start the app with Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### Authentication

- `POST /signup`
  - Request body: `name`, `email`, `password`
  - Creates a new user account.

- `POST /login`
  - Form data: `username` (email), `password`
  - Returns a JWT access token.

### Classes

- `POST /classes`
  - Requires Authorization header: `Bearer <access_token>`
  - Request body: `name`, `dateTime`, `instructor`, `availableSlots`
  - Creates a new fitness class.

- `GET /classes`
  - Returns all upcoming classes with available slots.

### Bookings

- `POST /book`
  - Requires Authorization header: `Bearer <access_token>`
  - Request body: `class_id`
  - Books the authenticated user into the requested class.

- `GET /bookings`
  - Requires Authorization header: `Bearer <access_token>`
  - Returns the authenticated user’s bookings.

## Example usage

### Signup

```bash
curl -X POST http://127.0.0.1:8000/signup \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","password":"Secret123"}'
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=alice@example.com&password=Secret123"
```

### Create a class

```bash
curl -X POST http://127.0.0.1:8000/classes \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"name":"Morning Yoga","dateTime":"2026-07-10T07:30:00","instructor":"Riya","availableSlots":10}'
```

### Book a class

```bash
curl -X POST http://127.0.0.1:8000/book \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"class_id":1}'
```

## Configuration

The project configuration is stored in `app/config.py`:

- `SECRET_KEY` — update for production
- `ALGORITHM` — JWT signing algorithm
- `ACCESS_TOKEN_EXPIRE_MINUTES` — token expiration in minutes

## Database

The app uses SQLite and creates `fitness.db` automatically when run.

## Sample data

Use the sample payloads in `sample_data.json` to exercise the API manually or with tools like Postman.

`sample_requests.http` contains ready-to-run request examples for VS Code REST Client.

## Notes
- Change `SECRET_KEY` before deploying to a production environment.
- API docs are available automatically at `/docs`.
