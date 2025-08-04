# URL Shortener Service

## Overview
This project is a simple URL shortening service, similar to bit.ly or tinyurl. It allows users to shorten long URLs, redirect short URLs to the original ones, and track analytics like click counts and creation timestamps.

## Prerequisites
- Python 3.8 or higher

## Setup (Should take < 5 minutes)
1. Clone or download this repository
2. Navigate to the `url-shortener` directory:
   ```bash
   cd url-shortener
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Start the application:

bash
Copy
Edit
python -m flask --app app.main run
The API will be available at: http://localhost:5000

Running Tests
bash
Copy
Edit
pytest
Features
Shorten URL Endpoint
POST /api/shorten

Accepts a long URL in JSON format.

Returns a 6-character short code and the corresponding short URL.

Example:

bash
Copy
Edit
curl -X POST http://localhost:5000/api/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/very/long/url"}'
Response:

json
Copy
Edit
{
  "short_code": "abc123",
  "short_url": "http://localhost:5000/abc123"
}
Redirect Endpoint
GET /<short_code>

Redirects to the original URL.

Returns 404 if short code doesn't exist.

Tracks each redirect by incrementing click count.

Analytics Endpoint
GET /api/stats/<short_code>

Returns:

Original URL

Click count

Creation timestamp

Example:

bash
Copy
Edit
curl http://localhost:5000/api/stats/abc123
Response:

json
Copy
Edit
{
  "url": "https://www.example.com/very/long/url",
  "clicks": 5,
  "created_at": "2024-01-01T10:00:00"
}
Technical Details
URL validation before shortening.

Short codes are 6 alphanumeric characters.

In-memory storage for URL mappings (no external databases).

Basic error handling and concurrency-safe operations.

At least 5 tests covering core functionality and edge cases.

Notes
No user authentication.

No custom short codes.

No rate limiting.

No web UI.