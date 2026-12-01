# URL Shortener

A Persian (RTL), responsive URL shortener built with **FastAPI**, **SQLAlchemy**, **SQLite**, and vanilla HTML/CSS/JavaScript. The frontend is served by the same FastAPI application, so the default setup does not require separate frontend hosting or CORS configuration.

## Features

- Create short links with a random 6-character code.
- Redirect short links to their original URLs.
- Track click counts and retrieve link statistics.
- Responsive Persian right-to-left frontend.
- Copy the generated short URL.

## Project structure

```text
url-shortener/
├── app/
│   ├── api/
│   │   ├── deps.py
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/urls.py
│   ├── core/config.py
│   ├── db/session.py
│   ├── models/url.py
│   ├── schemas/url.py
│   ├── services/url_service.py
│   └── main.py
├── index.html
├── requirements.txt
├── .env.example
└── README.md
```

## Run locally

Python 3.10+ is recommended.

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/Sadrasa833/url-shortener.git
   cd url-shortener
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. (Optional) Copy `.env.example` to `.env` and adjust the settings.

5. Start the API and frontend together:

   ```bash
   uvicorn app.main:app --reload
   ```

6. Open [http://127.0.0.1:8000](http://127.0.0.1:8000). API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

The SQLite database (`shortener.db`) and its tables are created automatically.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/urls/` | Create a short URL |
| `GET` | `/api/v1/urls/{short_code}/stats` | Get URL details and click count |
| `GET` | `/{short_code}` | Redirect to the original URL and increment clicks |

### Create a short URL

Request:

```http
POST /api/v1/urls/
Content-Type: application/json
```

```json
{
  "target_url": "https://example.com/some/long/path"
}
```

Successful response (`201 Created`):

```json
{
  "target_url": "https://example.com/some/long/path",
  "short_code": "aB12Cd",
  "short_url": "http://127.0.0.1:8000/aB12Cd",
  "clicks": 0,
  "created_at": "2026-12-01T10:00:00"
}
```

The `short_url` host is generated from `BASE_URL`. Set it to the public backend URL in production.

## Configuration

Environment variables (or values in a local `.env` file):

| Variable | Default | Purpose |
|---|---|---|
| `PROJECT_NAME` | `URL Shortener API` | FastAPI application title |
| `DATABASE_URL` | `sqlite:///./shortener.db` | SQLAlchemy database connection |
| `BASE_URL` | `http://127.0.0.1:8000` | Public base URL used in generated short links |
| `CORS_ORIGINS` | empty | Comma-separated allowed frontend origins, if hosted separately |

When the frontend and backend are deployed on the same origin, leave `CORS_ORIGINS` empty. If they are hosted separately, set it to the exact frontend origin(s), for example `https://my-frontend.example`.

## Deploy

Use an ASGI server command such as:

```bash
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
```

Configure `BASE_URL` to the public backend URL in the hosting provider. Make sure the host provides persistent storage for the SQLite file; otherwise use a managed database and set `DATABASE_URL` accordingly.

## License

No license file is currently included. Add a `LICENSE` file if you want to specify reuse terms.
