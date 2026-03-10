# World Monitor - System Architecture Documentation

## Table of Contents
1. [High-Level Architecture Overview](#high-level-architecture-overview)
2. [Component Interaction Flow](#component-interaction-flow)
3. [Data Flow Patterns](#data-flow-patterns)
4. [System Boundaries](#system-boundaries)
5. [Technology Integration Points](#technology-integration-points)

---

## High-Level Architecture Overview

### Architectural Pattern: Real-Time Intelligence Platform

World Monitor follows a **layered microservices architecture** with:
- **Client Tier**: Multi-platform (Web, Desktop, PWA, Mobile)
- **Edge Tier**: Serverless functions for low-latency API responses
- **Data Tier**: Multi-source aggregation with intelligent caching
- **AI Tier**: Hybrid cloud + edge ML inference

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              PRESENTATION LAYER                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   Web App    │  │ Desktop App  │  │     PWA      │  │ Mobile Web   │        │
│  │  (Vite/Vercel)│  │   (Tauri)    │  │(Workbox/SW)  │  │  (Responsive)│        │
│  │              │  │              │  │              │  │              │        │
│  │  • deck.gl   │  │  • Sidecar   │  │  • Offline   │  │  • Touch     │        │
│  │  • MapLibre  │  │  • Keychain  │  │  • Cached    │  │  • Gestures  │        │
│  │  • i18n      │  │  • Local API │  │  • Sync      │  │  • Adaptive  │        │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘        │
│         │                 │                  │                 │               │
│         └─────────────────┴──────────────────┴─────────────────┘               │
│                                   │                                             │
│                    ┌──────────────┴──────────────┐                             │
│                    │    Unified State Manager    │                             │
│                    │  (URL-based + localStorage) │                             │
│                    └──────────────┬──────────────┘                             │
└───────────────────────────────────┼─────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              EDGE/API LAYER                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Vercel Edge Functions (60+ endpoints)                │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │                      Function Categories                        │   │   │
│  │  ├──────────────┬──────────────┬──────────────┬──────────────────┤   │   │
│  │  │   Content    │     AI/ML    │    Data      │    Financial     │   │   │
│  │  │  Aggregation │   Pipeline   │   Adapters   │     Markets      │   │   │
│  │  ├──────────────┼──────────────┼──────────────┼──────────────────┤   │   │
│  │  │ • RSS Proxy  │ • Groq       │ • GDELT      │ • Yahoo Finance  │   │   │
│  │  │ • News       │   Summarize  │ • ACLED      │ • CoinGecko      │   │   │
│  │  │ • Webcams    │ • Classify   │ • USGS       │ • FRED           │   │   │
│  │  │ • YouTube    │ • Transformers│ • OpenSky   │ • Finnhub        │   │   │
│  │  │ • HN/Reddit  │ • NER        │ • NASA FIRMS │ • ETF Flows     │   │   │
│  │  └──────────────┴──────────────┴──────────────┴──────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Railway WebSocket Relay Server                       │   │
│  │  ┌──────────────┬──────────────┬──────────────┬─────────────────────┐  │   │
│  │  │   AIS        │   OpenSky    │  Wingbits    │    Custom Feeds     │  │   │
│  │  │  (Vessels)   │  (Aircraft)  │  (ADS-B)     │                     │  │   │
│  │  └──────────────┴──────────────┴──────────────┴─────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              DATA LAYER                                          │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐  │
│  │  Tier 1 Cache  │  │  Tier 2 Cache  │  │  Tier 3 Store  │  │  ML/AI Store │  │
│  │  (In-Memory)   │  │    (Redis)     │  │  (IndexedDB)   │  │  (Browser)   │  │
│  ├────────────────┤  ├────────────────┤  ├────────────────┤  ├──────────────┤  │
│  │ • 60s-900s TTL │  │• Upstash Redis │  │ • Historical   │  │ • Transformers│  │
│  │ • Per-session  │  │• 120s-900s TTL │  │ • Snapshots    │  │ • Embeddings │  │
│  │ • Request-coord│  │ • Deduplication│  │ • Offline data │  │ • NER models │  │
│  └────────────────┘  │ • Temporal     │  │ • User prefs   │  │ • ONNX cache │  │
│                      │   baselines    │  └────────────────┘  └──────────────┘  │
│                      └────────────────┘                                         │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          EXTERNAL DATA SOURCES                                   │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌────────┐│
│  │    GDELT     │ │    ACLED     │ │   OpenSky    │ │    USGS      │ │  NASA  ││
│  │ (Global News)│ │  (Conflict)  │ │   (Flights)  │ │(Earthquakes) │ │(FIRES) ││
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ └────────┘│
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌────────┐│
│  │ Yahoo Finance│ │  CoinGecko   │ │    FRED      │ │   Groq AI    │ │OpenRouter│
│  │  (Markets)   │ │   (Crypto)   │ │ (Economic)   │ │ (LLM/ML)     │ │(Backup) │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ └────────┘│
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐          │
│  │  150+ RSS    │ │    IMDb      │ │   YouTube    │ │   Marine     │          │
│  │    Feeds     │ │ (Notable)    │ │   (Live)     │ │ Traffic(AIS) │          │
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘          │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## Component Interaction Flow

### 1. News Aggregation Flow

```
┌──────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Source  │     │  RSS Proxy   │     │  AI Pipeline │     │   Client     │
│  (Feed)  │────▶│  (Edge Fn)   │────▶│  (Groq/LLM)  │────▶│  (Display)   │
└──────────┘     └──────────────┘     └──────────────┘     └──────────────┘
     │                  │                     │                   │
     │                  │                     │                   │
     ▼                  ▼                     ▼                   ▼
  Raw RSS          CORS + Cache          Classification      NewsPanel
  XML/JSON         60s TTL               + Entity Extraction   Virtual Scroll
                                                        +
                                                   URL State Sync
```

### 2. Geospatial Data Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   GeoJSON    │     │  Map Service │     │   deck.gl    │     │    User      │
│   Sources    │────▶│  (Vercel)    │────▶│  Renderer    │────▶│ Interaction  │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
     │                  │                     │                   │
     │                  │                     │                   │
     ▼                  ▼                     ▼                   ▼
 Country            CDN Cache              WebGL                 Click
 Boundaries         24h TTL                Clustering            Hover
 Infrastructure                           Heatmaps              Zoom
                                         3D Extrusion          Rotate
```

### 3. Real-Time Data Stream (WebSocket)

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  AIS/OpenSky │     │   Railway    │     │   Client     │     │  Map Layer   │
│   Sources    │────▶│    Relay     │────▶│   WebSocket  │────▶│   Update     │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
     │                  │                     │                   │
     ▼                  ▼                     ▼                   ▼
 Vessel/Aircraft    gzip compression      Connection state      Live markers
 positions          OAuth2 auth           management            Animation
```

### 4. Desktop App Data Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Tauri      │     │  Node.js     │     │  Cloud       │     │  Fallback    │
│   Frontend   │◀───▶│   Sidecar    │◀───▶│    APIs      │◀────│   (Cached)   │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
     │                  │                     │                   │
     │                  │                     │                   │
     ▼                  ▼                     ▼                   ▼
 WebView            Port 46123            If offline          IndexedDB
 Rust runtime       Local API server      use last known      historical
 OS keychain        Gzip compression      position            snapshots
```

---

## Data Flow Patterns

### Pattern 1: Three-Tier Caching

```
User Request
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│                     TIER 1: In-Memory Cache                      │
│                      (Application State)                         │
│  • Panel states                                                  │
│  • Map viewport                                                  │
│  • Current selections                                            │
│  • TTL: Session duration                                         │
└─────────────────────────────────┬───────────────────────────────┘
                                  │ MISS
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     TIER 2: Redis Cache                          │
│                      (Upstash Global)                            │
│  • API responses                                                 │
│  • Classification results                                        │
│  • Deduplication hashes                                          │
│  • TTL: 60s - 900s                                               │
└─────────────────────────────────┬───────────────────────────────┘
                                  │ MISS
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     TIER 3: Upstream API                         │
│                      (External Sources)                          │
│  • Rate limited                                                  │
│  • Cached on fetch                                               │
│  • Circuit breaker protected                                     │
└─────────────────────────────────────────────────────────────────┘
```

### Pattern 2: AI Pipeline Flow

```
Raw Headline/Content
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 1: Deduplication                        │
│  • Hash headline (SHA-256)                                       │
│  • Check Redis cache                                             │
│  • Skip if processed in last 24h                                 │
└─────────────────────────────────┬───────────────────────────────┘
                                  │ New content
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 2: Classification                       │
│  • Primary: Groq (Llama 3.1 8B)                                  │
│  • Fallback: OpenRouter                                          │
│  • Categories: Conflict, Economy, Technology, etc.               │
│  • Entities extraction                                           │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 3: Geocoding                            │
│  • Location entity recognition                                   │
│  • Country detection via GeoJSON                                 │
│  • Coordinate lookup                                             │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 4: Storage                              │
│  • Cache classification (24h TTL)                                │
│  • Store in application state                                    │
│  • Update map layers                                             │
└─────────────────────────────────────────────────────────────────┘
```

### Pattern 3: Real-Time Stream Processing

```
External Stream (AIS/OpenSky)
    │
    ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 1: Ingestion                            │
│  • WebSocket connection                                          │
│  • OAuth2 authentication                                         │
│  • gzip decompression                                            │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 2: Filtering                            │
│  • Geographic bounds check                                       │
│  • Velocity/heading validation                                   │
│  • Duplicate elimination                                         │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 3: Transformation                       │
│  • Coordinate projection                                         │
│  • Entity type classification                                    │
│  • Threat scoring (if applicable)                                │
└─────────────────────────────────┬───────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     STEP 4: Distribution                         │
│  • Broadcast to connected clients                                │
│  • Update map markers                                            │
│  • Store last known position (IndexedDB)                         │
└─────────────────────────────────────────────────────────────────┘
```

### Pattern 4: Offline-First Synchronization

```
Online State                        Offline State
    │                                   │
    ▼                                   ▼
┌─────────────────┐              ┌─────────────────┐
│  Fetch data     │              │  Load from      │
│  from APIs      │              │  IndexedDB      │
└────────┬────────┘              └────────┬────────┘
         │                                │
         ▼                                ▼
┌─────────────────┐              ┌─────────────────┐
│  Store in       │              │  Display cached │
│  IndexedDB      │              │  data           │
└────────┬────────┘              └────────┬────────┘
         │                                │
         ▼                                ▼
┌─────────────────┐              ┌─────────────────┐
│  Display +      │              │  Queue user     │
│  cache assets   │              │  actions        │
└─────────────────┘              └─────────────────┘
                                          │
                    Connection Restored   │
                              │           │
                              ▼           ▼
                    ┌─────────────────────────────┐
                    │  Sync queued actions         │
                    │  Refresh stale data          │
                    │  Update UI                   │
                    └─────────────────────────────┘
```

---

## System Boundaries

### Security Boundaries

```
┌─────────────────────────────────────────────────────────────────┐
│                     PUBLIC ZONE (Internet)                       │
│  • Static assets (CDN)                                           │
│  • Public API endpoints                                          │
│  • RSS feeds (proxy)                                             │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼ (CORS + Rate Limiting)
┌─────────────────────────────────────────────────────────────────┐
│                     EDGE ZONE (Vercel)                           │
│  • Edge Functions                                                │
│  • API aggregation                                               │
│  • AI processing                                                 │
│  • Redis caching                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼ (Auth tokens, circuit breakers)
┌─────────────────────────────────────────────────────────────────┐
│                     DATA ZONE (External APIs)                    │
│  • GDELT                                                         │
│  • ACLED                                                         │
│  • Financial APIs                                                │
│  • Geospatial services                                           │
└─────────────────────────────────────────────────────────────────┘
```

### Trust Boundaries

| Boundary | Trust Level | Components |
|----------|-------------|------------|
| **Browser** | User-controlled | LocalStorage, IndexedDB, Session state |
| **Desktop** | User-controlled + OS | Tauri shell, keychain, local files |
| **Edge** | Service provider | Vercel functions, Redis |
| **External** | Third-party | All data sources |

### Network Boundaries

```
┌─────────────────────────────────────────────────────────────────┐
│                     CLIENT NETWORK                               │
│  • Localhost (desktop sidecar)                                   │
│  • Browser sandbox                                               │
│  • Service Worker (PWA)                                          │
└─────────────────────────────────────────────────────────────────┘
                              │ HTTPS/WSS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     CDN/EDGE NETWORK                             │
│  • Vercel Edge Network                                           │
│  • CloudFront/Cloudflare                                         │
│  • Regional POPs                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     UPSTREAM NETWORK                             │
│  • External APIs                                                 │
│  • WebSocket relays                                              │
│  • Third-party services                                          │
└─────────────────────────────────────────────────────────────────┘
```

---

## Technology Integration Points

### Frontend Integration Matrix

| Component | Input | Output | Event System |
|-----------|-------|--------|--------------|
| **MapContainer** | GeoJSON, Coordinates | Rendered layers, Picking info | Custom events, URL sync |
| **NewsPanel** | RSS/JSON | Virtual DOM list | Scroll, filter, read |
| **SearchModal** | User query | Search results | Selection, navigation |
| **CountryBrief** | Country code | Aggregated intel | Panel coordination |
| **CIIPanel** | Layer toggles | Threat assessment | Real-time updates |

### API Integration Patterns

```typescript
// Pattern: Cached API Call
async function cachedApiCall(endpoint: string, ttl: number = 300) {
  const cacheKey = `api:${endpoint}`;

  // Try Redis cache
  const cached = await redis.get(cacheKey);
  if (cached) return JSON.parse(cached);

  // Fetch from upstream
  const response = await fetch(endpoint);
  const data = await response.json();

  // Store in cache
  await redis.setex(cacheKey, ttl, JSON.stringify(data));

  return data;
}

// Pattern: Circuit Breaker
class CircuitBreaker {
  private failures = 0;
  private threshold = 5;
  private timeout = 60000;
  private state: 'CLOSED' | 'OPEN' | 'HALF_OPEN' = 'CLOSED';

  async execute(fn: () => Promise<any>) {
    if (this.state === 'OPEN') {
      throw new Error('Circuit breaker is OPEN');
    }

    try {
      const result = await fn();
      this.onSuccess();
      return result;
    } catch (error) {
      this.onFailure();
      throw error;
    }
  }

  private onSuccess() {
    this.failures = 0;
    this.state = 'CLOSED';
  }

  private onFailure() {
    this.failures++;
    if (this.failures >= this.threshold) {
      this.state = 'OPEN';
      setTimeout(() => this.state = 'HALF_OPEN', this.timeout);
    }
  }
}

// Pattern: WebSocket Manager
class WebSocketManager {
  private ws: WebSocket | null = null;
  private reconnectAttempts = 0;
  private maxReconnect = 5;

  connect(url: string) {
    this.ws = new WebSocket(url);

    this.ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.handleMessage(data);
    };

    this.ws.onclose = () => {
      if (this.reconnectAttempts < this.maxReconnect) {
        setTimeout(() => this.connect(url), 1000 * this.reconnectAttempts);
        this.reconnectAttempts++;
      }
    };
  }

  private handleMessage(data: any) {
    // Dispatch to appropriate handler
    eventBus.emit('websocket:data', data);
  }
}
```

### Data Source Integration Specs

| Source | Protocol | Auth | Rate Limit | Cache TTL |
|--------|----------|------|------------|-----------|
| GDELT | HTTP | None | - | 300s |
| ACLED | HTTP | Token | 1000/day | 3600s |
| OpenSky | WebSocket | OAuth2 | - | 0s (real-time) |
| Yahoo Finance | HTTP | - | - | 60s |
| Groq | HTTP | API Key | 100/min | 86400s (classifications) |
| USGS | HTTP | None | - | 180s |

---

## Performance Characteristics

### Latency Budgets

| Operation | Target | Maximum |
|-----------|--------|---------|
| Initial page load | 2s | 5s |
| Map initial render | 1s | 3s |
| API response (cached) | 50ms | 100ms |
| API response (fresh) | 500ms | 2000ms |
| Search results | 100ms | 500ms |
| Country brief load | 2s | 5s |
| Real-time update | 100ms | 500ms |

### Resource Budgets

| Resource | Target | Maximum |
|----------|--------|---------|
| Bundle size (initial) | 200KB | 500KB |
| Memory usage | 100MB | 200MB |
| IndexedDB storage | 50MB | 100MB |
| Concurrent WebSockets | 3 | 5 |
| Concurrent API calls | 10 | 20 |

---

## Scalability Considerations

### Horizontal Scaling
- Edge functions scale automatically with Vercel
- Redis (Upstash) provides distributed caching
- CDN handles static asset delivery globally

### Vertical Scaling
- Web workers for ML inference (Transformers.js)
- Virtual scrolling for large lists (10K+ items)
- Level-of-detail (LOD) for map features

### Bottleneck Analysis
| Component | Bottleneck | Mitigation |
|-----------|-----------|------------|
| AI classification | Groq rate limits | Fallback to OpenRouter, client-side ML |
| Map rendering | GPU memory | LOD, clustering, layer culling |
| API aggregation | External rate limits | Intelligent caching, request batching |
| WebSocket relay | Connection count | Horizontal scaling via Railway |

---

## Documentation Conventions

### Diagram Notation
- `────▶` Synchronous flow
- `────▶` Async/await flow
- `◀───▶` Bidirectional communication
- `[Box]` Component/process
- `(Text)` Description/annotation

### File References
- `src/` - Application source code
- `api/` - Edge function endpoints
- `src-tauri/` - Desktop application
- `data/` - Static data assets

---

**Next:** See [Component Architecture](./02-COMPONENT-ARCHITECTURE.md) for detailed component design.
