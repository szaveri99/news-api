# News Aggregator API

A simple **News Aggregator API** built with FastAPI that collects news articles from multiple RSS feeds and returns them as a JSON API. This API can be used by frontend applications to display the latest news from various sources in Hindi.

## Features

* Fetches news from multiple RSS feeds
* Extracts article title, link, publish date, and image
* Returns structured JSON data
* Simple REST API endpoints
* Ready for deployment on cloud platforms

## News Sources

Currently the API aggregates news from:

* Aaj Tak
* ABP News
* Zee News
* NDTV India
* India TV
* BBC Hindi

## Project Structure

```
news-api/
│
├── main.py            # FastAPI application
├── requirements.txt   # Python dependencies
└── README.md
```

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/news-api.git
cd news-api
```

Create a virtual environment:

```
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

## Running the API Locally

Start the server using uvicorn:

```
uvicorn main:app --reload
```

The API will start at:

```
http://127.0.0.1:8000
```

## API Endpoints

### Get all news

```
GET /news
```

Example:

```
http://127.0.0.1:8000/news
```

### Get news from a specific source

```
GET /news/{source}
```

Example:

```
/news/bbc
/news/aajtak
/news/zee
```

## Example Response

```json
{
  "articles": [
    {
      "source": "bbc",
      "title": "Example news headline",
      "link": "https://example.com/article",
      "published": "Mon, 16 Mar 2026",
      "image": "https://example.com/image.jpg"
    }
  ]
}
```

## API Documentation

FastAPI automatically provides interactive documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

## Deployment

You can deploy this API on platforms like:

* Render
* Railway
* VPS (DigitalOcean, Linode, Vultr)

Example start command for deployment:

```
uvicorn main:app --host 0.0.0.0 --port $PORT
```

## Usage Example (Frontend)

Example JavaScript fetch request:

```javascript
fetch("https://your-api-domain.com/news")
  .then(res => res.json())
  .then(data => console.log(data))
```

## Dependencies

* fastapi
* uvicorn
* feedparser
* httpx
* cachetools

## License

MIT License

## Author

Created for a news aggregation service using RSS feeds.
