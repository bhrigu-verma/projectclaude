# World Monitor - API Reference

## Base URL

```
Production: https://worldmonitor.app/api/
Development: http://localhost:3000/api/
India Monitor: https://indiamonitor.in/api/
```

---

## Authentication

Most endpoints are public. Some require API keys passed as headers:

```
X-API-Key: your_api_key_here
```

---

## News & Content APIs

### RSS Proxy

```
GET /api/rss-proxy?url={feed_url}
```

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| url | string | Yes | RSS feed URL |
| limit | number | No | Max items (default: 20) |

**Response:**
```json
{
  "items": [
    {
      "title": "Article Title",
      "link": "https://example.com/article",
      "pubDate": "2024-02-15T10:30:00Z",
      "description": "Summary..."
    }
  ]
}
```

### GDELT Geographic Events

```
GET /api/gdelt-geo?date={YYYY-MM-DD}
```

**Response:**
```json
{
  "events": [
    {
      "id": "123456789",
      "date": "2024-02-15",
      "location": { "lat": 28.6, "lng": 77.2 },
      "country": "IN",
      "eventType": " protests",
      "severity": 5
    }
  ]
}
```

---

## Financial APIs

### Yahoo Finance

```
GET /api/yahoo-finance?symbol={TICKER}
```

**Example:** `/api/yahoo-finance?symbol=AAPL`

**Response:**
```json
{
  "symbol": "AAPL",
  "price": 185.92,
  "change": 2.15,
  "changePercent": 1.17,
  "volume": 54200000
}
```

### CoinGecko (Crypto)

```
GET /api/coingecko?ids={coin_id}
```

**Example:** `/api/coingecko?ids=bitcoin,ethereum`

**Response:**
```json
{
  "bitcoin": {
    "usd": 52145.23,
    "inr": 4325000,
    "usd_24h_change": 2.5
  }
}
```

### FRED Economic Data

```
GET /api/fred-data?series={SERIES_ID}
```

**Example:** `/api/fred-data?series=GDP`

---

## Geopolitical APIs

### ACLED Conflict Data

```
GET /api/acled?country={ISO_CODE}
```

**Response:**
```json
{
  "conflicts": [
    {
      "date": "2024-02-10",
      "location": { "lat": 34.5, "lng": 69.2 },
      "fatalities": 12,
      "type": "Battles"
    }
  ]
}
```

### Earthquakes (USGS)

```
GET /api/earthquakes?minmagnitude={min}&days={days}
```

**Example:** `/api/earthquakes?minmagnitude=4.0&days=7`

---

## Transportation APIs

### OpenSky (Aircraft)

```
GET /api/opensky?bbox={lat1,lon1,lat2,lon2}
```

**Response:**
```json
{
  "states": [
    ["icao24", "callsign", "origin_country", ...]
  ]
}
```

### AIS (Vessels)

```
GET /api/ais-snapshot?lat={lat}&lng={lng}&radius={nm}
```

---

## AI/ML APIs

### Groq Summarization

```
POST /api/groq-summarize
Content-Type: application/json

{
  "text": "long article text here...",
  "max_tokens": 200
}
```

**Response:**
```json
{
  "summary": "Brief summary of the text",
  "tokens_used": 150
}
```

### Event Classification

```
POST /api/classify-event
Content-Type: application/json

{
  "headline": "Event headline",
  "description": "Event description"
}
```

**Response:**
```json
{
  "category": "conflict",
  "confidence": 0.92,
  "entities": ["Country", "Organization"]
}
```

---

## India Monitor APIs

### NSE Stock Data

```
GET /api/india/nse-data?symbol={SYMBOL}
GET /api/india/nse-data?index={INDEX}
```

**Examples:**
- `/api/india/nse-data?symbol=RELIANCE`
- `/api/india/nse-data?index=NIFTY%2050`

**Response:**
```json
{
  "symbol": "RELIANCE",
  "name": "Reliance Industries Ltd",
  "lastPrice": 2945.50,
  "change": 25.30,
  "pChange": 0.87,
  "volume": 5234120
}
```

### RBI Indicators

```
GET /api/india/rbi-indicators
```

**Response:**
```json
{
  "repoRate": { "current": 6.5, "change": -0.25 },
  "inflation": { "cpi": 5.1, "wpi": 2.5 },
  "forexReserves": { "total": 620.5, "unit": "USD_Billion" },
  "gdpGrowth": { "current": 7.6, "projection": 7.0 }
}
```

### State Data

```
GET /api/india/state?code={STATE_CODE}
GET /api/india/state?all=true
```

**Example:** `/api/india/state?code=MH`

**Response:**
```json
{
  "code": "MH",
  "name": "Maharashtra",
  "capital": "Mumbai",
  "cm": "Eknath Shinde",
  "population": 125000000,
  "gdp": 3500000,
  "literacyRate": 84.8,
  "majorCities": ["Mumbai", "Pune", "Nagpur"]
}
```

### Border Alerts

```
GET /api/india/border-alerts?border={TYPE}&severity={LEVEL}
```

**Parameters:**
| Name | Options | Description |
|------|---------|-------------|
| border | lac, loc, ib | Border type |
| severity | critical, high, medium, low | Alert severity |

**Response:**
```json
{
  "alerts": [
    {
      "id": "lac-2024-001",
      "borderType": "lac",
      "severity": "high",
      "title": "Chinese buildup detected",
      "location": "Eastern Ladakh",
      "coordinates": { "lat": 33.7, "lng": 78.5 },
      "timestamp": "2024-02-15T08:30:00Z"
    }
  ]
}
```

---

## Error Handling

All errors follow this format:

```json
{
  "error": "Error type",
  "message": "Human-readable description",
  "code": "ERROR_CODE",
  "timestamp": "2024-02-15T10:30:00Z"
}
```

### HTTP Status Codes

| Code | Meaning | Common Causes |
|------|---------|---------------|
| 200 | OK | Success |
| 304 | Not Modified | Cached response valid |
| 400 | Bad Request | Missing parameters |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Server Error | Upstream API failure |
| 503 | Service Unavailable | Maintenance |

---

## Rate Limits

| Endpoint | Limit | Window |
|----------|-------|--------|
| RSS Proxy | 100 | per minute |
| Groq AI | 100 | per minute |
| NSE Data | 100 | per minute |
| Border Alerts | 60 | per minute |
| General APIs | 1000 | per hour |

---

## Caching

| Endpoint | Cache Duration |
|----------|----------------|
| RSS feeds | 60 seconds |
| Market data | 60 seconds |
| Border alerts | 5 minutes |
| State data | 24 hours |
| Economic indicators | 1 hour |
| AI classification | 24 hours |

---

**Version:** 1.0
**Last Updated:** February 2026
