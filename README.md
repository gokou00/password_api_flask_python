# Password API

A small Flask API that generates random passwords and rates how strong a password looks. A sample `client.py` script shows how to call the check endpoint.

## Features

- **Health check** — confirm the server is running
- **Generate** — create a random password of a given length (8–64 characters)
- **Check** — score a password and return a `Strong` or `Weak` rating

## Requirements

- Python 3.10+ (developed with 3.14)
- [Flask](https://flask.palletsprojects.com/) — API server
- [requests](https://requests.readthedocs.io/) — used by `client.py`

## Setup

```bash
# From the project directory
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install flask requests
```

## Run the server

```bash
python3 app.py
```

The API listens on `http://127.0.0.1:5000`.

## API endpoints

### `GET /health`

Returns server status.

```bash
curl http://127.0.0.1:5000/health
```

Example response:

```json
{"status": "ok"}
```

### `GET /generate`

Generates a random password. Optional query param `length` (default `16`, clamped to 8–64).

```bash
curl "http://127.0.0.1:5000/generate"
curl "http://127.0.0.1:5000/generate?length=24"
```

Example response:

```json
{"password": "aB3$xY9!", "length": 16}
```

### `POST /check`

Rates a password. Send JSON with a `password` field.

```bash
curl -X POST http://127.0.0.1:5000/check \
  -H "Content-Type: application/json" \
  -d '{"password": "Tr9GS7W2"}'
```

Example response:

```json
{"rating": "Strong", "score": 10}
```

If `password` is missing or empty, the API returns `400`:

```json
{"error": "No Password"}
```

Scoring is a simple heuristic: number of unique characters plus length divided by 4. A score of 8 or higher is rated `Strong`; otherwise `Weak`.

## Sample client

With the server running in one terminal, in another:

```bash
python3 client.py
```

`client.py` posts a sample password to `/check` and prints the JSON response.

## Project layout

| File       | Role                                      |
|------------|-------------------------------------------|
| `app.py`   | Flask API (health, generate, check)       |
| `client.py`| Example requests client for `/check`      |
