# World Monitor - Implementation Deep Dive

## Feature Implementation Guide

This document provides detailed technical implementation details for key World Monitor features, explaining the algorithms, design patterns, and integration approaches used.

---

## Table of Contents
1. [News Aggregation System](#news-aggregation-system)
2. [AI Classification Pipeline](#ai-classification-pipeline)
3. [Geographic Intelligence](#geographic-intelligence)
4. [Real-Time Data Streaming](#real-time-data-streaming)
5. [Caching Strategy](#caching-strategy)
6. [Mobile-First Architecture](#mobile-first-architecture)

---

## News Aggregation System

### Architecture Overview

```
150+ RSS Feeds
    │
    ├─▶ RSS Proxy (Edge Function)
    │       │
    │       ├─▶ CORS Proxy
    │       ├─▶ Rate Limiting
    │       └─▶ XML/JSON Parsing
    │
    ├─▶ Deduplication (Redis)
    │
    ├─▶ AI Classification
    │       │
    │       ├─▶ Entity Extraction
    │       └─▶ Geocoding
    │
    └─▶ NewsPanel (Virtual List)
```

### RSS Proxy Implementation

```javascript
// api/rss-proxy.js
export default async function handler(req, res) {
  const { url, limit = 20 } = req.query;

  // Validate URL against allowlist
  if (!isAllowedDomain(url)) {
    return res.status(403).json({ error: 'Domain not allowed' });
  }

  try {
    // Check cache
    const cacheKey = `rss:${hash(url)}`;
    const cached = await redis.get(cacheKey);
    if (cached) {
      return res.json(JSON.parse(cached));
    }

    // Fetch feed
    const response = await fetch(url, {
      headers: { 'User-Agent': 'WorldMonitor/1.0' }
    });

    const xml = await response.text();
    const feed = parseRSS(xml);

    // Normalize items
    const items = feed.items.slice(0, limit).map(item => ({
      title: item.title,
      link: item.link,
      pubDate: item.pubDate,
      description: item.description,
      source: feed.title
    }));

    // Cache for 5 minutes
    await redis.setex(cacheKey, 300, JSON.stringify({ items }));

    return res.json({ items });
  } catch (error) {
    return res.status(500).json({ error: error.message });
  }
}
```

### Virtual List Implementation

```typescript
// src/components/VirtualList.ts
export class VirtualList {
  private container: HTMLElement;
  private items: any[] = [];
  private itemHeight = 80;
  private buffer = 5;
  private visibleCount = 0;

  constructor(container: HTMLElement) {
    this.container = container;
    this.setupScrollListener();
  }

  setItems(items: any[]) {
    this.items = items;
    this.calculateVisibleCount();
    this.render();
  }

  private calculateVisibleCount() {
    const containerHeight = this.container.clientHeight;
    this.visibleCount = Math.ceil(containerHeight / this.itemHeight) + this.buffer * 2;
  }

  private render() {
    const scrollTop = this.container.scrollTop;
    const startIndex = Math.floor(scrollTop / this.itemHeight) - this.buffer;
    const endIndex = startIndex + this.visibleCount;

    const visibleItems = this.items.slice(
      Math.max(0, startIndex),
      Math.min(this.items.length, endIndex)
    );

    // Render only visible items
    const html = visibleItems.map((item, index) => `
      <div class="item" style="transform: translateY(${(startIndex + index) * this.itemHeight}px)"
           data-index="${startIndex + index}">
        ${this.renderItem(item)}
      </div>
    `).join('');

    this.container.innerHTML = html;
  }

  private setupScrollListener() {
    let ticking = false;

    this.container.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          this.render();
          ticking = false;
        });
        ticking = true;
      }
    });
  }
}
```

---

## AI Classification Pipeline

### Pipeline Flow

```
Raw Headline
    │
    ▼
[1] Hash Generation (SHA-256)
    │
    ▼
[2] Deduplication Check (Redis)
    │
    ├─▶ Duplicate ──▶ Skip
    │
    └─▶ New ──▶ Continue
    │
    ▼
[3] Groq Classification
    │
    ├─▶ Primary: Llama 3.1 8B
    │
    └─▶ Fallback: OpenRouter
    │
    ▼
[4] Entity Extraction
    │
    ├─▶ Countries
    ├─▶ Organizations
    └─▶ People
    │
    ▼
[5] Geocoding
    │
    ├─▶ Location entities
    └─▶ Country detection
    │
    ▼
[6] Storage & Display
```

### Classification Implementation

```javascript
// api/classify-event.js
const CATEGORIES = [
  'conflict', 'economy', 'politics', 'disaster',
  'technology', 'diplomacy', 'terrorism', 'protest'
];

export default async function handler(req, res) {
  const { headline, description } = req.body;

  // Step 1: Check cache
  const hash = sha256(headline);
  const cached = await redis.get(`classify:${hash}`);
  if (cached) {
    return res.json(JSON.parse(cached));
  }

  try {
    // Step 2: Groq classification
    const prompt = `Classify this news headline into one of: ${CATEGORIES.join(', ')}.
    Also extract countries, organizations, and people mentioned.

    Headline: ${headline}
    Description: ${description || 'N/A'}

    Respond in JSON format:
    {
      "category": "category_name",
      "confidence": 0.0-1.0,
      "entities": {
        "countries": [],
        "organizations": [],
        "people": []
      },
      "locations": []
    }`;

    const response = await groq.chat.completions.create({
      model: 'llama-3.1-8b-instant',
      messages: [{ role: 'user', content: prompt }],
      temperature: 0.1,
      max_tokens: 500
    });

    const result = JSON.parse(response.choices[0].message.content);

    // Step 3: Geocode locations
    if (result.locations?.length > 0) {
      result.coordinates = await geocodeLocations(result.locations);
    }

    // Step 4: Cache result
    await redis.setex(`classify:${hash}`, 86400, JSON.stringify(result));

    return res.json(result);

  } catch (error) {
    // Fallback to OpenRouter
    return fallbackClassification(req, res);
  }
}
```

### Entity Extraction

```typescript
// src/utils/entity-extraction.ts
import { pipeline } from '@xenova/transformers';

class EntityExtractor {
  private nerPipeline: any;

  async initialize() {
    this.nerPipeline = await pipeline(
      'token-classification',
      'Xenova/bert-base-NER'
    );
  }

  async extract(text: string) {
    const results = await this.nerPipeline(text);

    const entities = {
      persons: [] as string[],
      organizations: [] as string[],
      locations: [] as string[],
      countries: [] as string[]
    };

    for (const entity of results) {
      switch (entity.entity) {
        case 'B-PER':
        case 'I-PER':
          entities.persons.push(entity.word);
          break;
        case 'B-ORG':
        case 'I-ORG':
          entities.organizations.push(entity.word);
          break;
        case 'B-LOC':
        case 'I-LOC':
          entities.locations.push(entity.word);
          break;
      }
    }

    // Map locations to countries
    entities.countries = await this.mapToCountries(entities.locations);

    return entities;
  }

  private async mapToCountries(locations: string[]): Promise<string[]> {
    // Use local GeoJSON for country detection
    // Ray-casting algorithm for point-in-polygon
  }
}
```

---

## Geographic Intelligence

### Deck.gl Layer Stack

```typescript
// src/components/DeckGLMap.ts
const layers = [
  // Base map
  new MapLibreLayer({
    id: 'base-map',
    style: 'https://demotiles.maplibre.org/style.json'
  }),

  // Heatmap for events
  new HeatmapLayer({
    id: 'event-heatmap',
    data: events,
    getPosition: d => [d.lng, d.lat],
    getWeight: d => d.severity,
    radiusPixels: 50
  }),

  // Scatterplot for individual events
  new ScatterplotLayer({
    id: 'events',
    data: events,
    getPosition: d => [d.lng, d.lat],
    getRadius: d => d.severity * 1000,
    getFillColor: d => getColorByCategory(d.category),
    pickable: true,
    onClick: info => showEventDetail(info.object)
  }),

  // Arc layer for connections
  new ArcLayer({
    id: 'connections',
    data: connections,
    getSourcePosition: d => [d.source.lng, d.source.lat],
    getTargetPosition: d => [d.target.lng, d.target.lat],
    getHeight: 0.5,
    getWidth: 2
  }),

  // 3D buildings (for city zoom)
  new PolygonLayer({
    id: 'buildings',
    data: buildings,
    extruded: true,
    getPolygon: d => d.contour,
    getElevation: d => d.height,
    getFillColor: [74, 80, 87]
  })
];
```

### Country Detection Algorithm

```typescript
// src/utils/country-detection.ts
import * as turf from '@turf/turf';

class CountryDetector {
  private countriesGeoJSON: any;

  async loadCountries() {
    const response = await fetch('/data/countries.geojson');
    this.countriesGeoJSON = await response.json();
  }

  detectCountry(lat: number, lng: number): string | null {
    const point = turf.point([lng, lat]);

    for (const feature of this.countriesGeoJSON.features) {
      if (turf.booleanPointInPolygon(point, feature.geometry)) {
        return feature.properties.ISO_A3;
      }
    }

    return null;
  }

  // Welford's online algorithm for anomaly detection
  detectAnomaly(lat: number, lng: number, country: string): boolean {
    const baseline = this.getBaseline(country);
    const distance = turf.distance(
      point,
      turf.point([baseline.center.lng, baseline.center.lat])
    );

    // Update running statistics
    baseline.count++;
    const delta = distance - baseline.mean;
    baseline.mean += delta / baseline.count;
    baseline.m2 += delta * (distance - baseline.mean);

    if (baseline.count < 2) return false;

    const variance = baseline.m2 / (baseline.count - 1);
    const stdDev = Math.sqrt(variance);

    // Anomaly if > 3 sigma
    return Math.abs(distance - baseline.mean) > 3 * stdDev;
  }
}
```

---

## Real-Time Data Streaming

### WebSocket Architecture

```
External Source (AIS/OpenSky)
    │
    ▼
Railway Relay Server
    │
    ├─▶ OAuth2 Auth
    ├─▶ gzip Compression
    └─▶ Rate Limiting
    │
    ▼
Client WebSocket
    │
    ├─▶ Connection Manager
    ├─▶ Message Parser
    └─▶ State Update
    │
    ▼
Map Layer Update
```

### WebSocket Manager

```typescript
// src/utils/websocket-manager.ts
class WebSocketManager {
  private ws: WebSocket | null = null;
  private reconnectAttempts = 0;
  private maxReconnect = 5;
  private messageHandlers: Map<string, Function[]> = new Map();

  connect(url: string) {
    this.ws = new WebSocket(url);

    this.ws.onopen = () => {
      this.reconnectAttempts = 0;
      this.authenticate();
    };

    this.ws.onmessage = (event) => {
      const message = JSON.parse(event.data);
      this.handleMessage(message);
    };

    this.ws.onclose = () => {
      if (this.reconnectAttempts < this.maxReconnect) {
        setTimeout(
          () => this.connect(url),
          1000 * Math.pow(2, this.reconnectAttempts)
        );
        this.reconnectAttempts++;
      }
    };

    this.ws.onerror = (error) => {
      console.error('WebSocket error:', error);
    };
  }

  private handleMessage(message: any) {
    const handlers = this.messageHandlers.get(message.type) || [];
    handlers.forEach(handler => handler(message.data));
  }

  subscribe(type: string, handler: Function) {
    if (!this.messageHandlers.has(type)) {
      this.messageHandlers.set(type, []);
    }
    this.messageHandlers.get(type)!.push(handler);
  }

  private authenticate() {
    this.ws?.send(JSON.stringify({
      type: 'auth',
      token: this.getAuthToken()
    }));
  }
}
```

---

## Caching Strategy

### Three-Tier Cache

```
Request
    │
    ├─▶ [1] Memory Cache (60s-300s)
    │       │
    │       ├─▶ HIT ──▶ Return
    │       │
    │       └─▶ MISS
    │
    ├─▶ [2] Redis Cache (300s-3600s)
    │       │
    │       ├─▶ HIT ──▶ Update Memory ──▶ Return
    │       │
    │       └─▶ MISS
    │
    └─▶ [3] Upstream API
            │
            ├─▶ Fetch
            │
            └─▶ Update Redis ──▶ Update Memory ──▶ Return
```

### Cache Implementation

```typescript
// src/utils/cache.ts
class TieredCache {
  private memory: Map<string, { value: any; expiry: number }> = new Map();
  private redis: Redis;

  async get(key: string, ttl: number): Promise<any> {
    // Check memory
    const memItem = this.memory.get(key);
    if (memItem && memItem.expiry > Date.now()) {
      return memItem.value;
    }

    // Check Redis
    const redisItem = await this.redis.get(key);
    if (redisItem) {
      const parsed = JSON.parse(redisItem);
      // Populate memory cache
      this.memory.set(key, {
        value: parsed,
        expiry: Date.now() + (ttl * 1000)
      });
      return parsed;
    }

    return null;
  }

  async set(key: string, value: any, ttl: number): Promise<void> {
    // Set in memory
    this.memory.set(key, {
      value,
      expiry: Date.now() + (ttl * 1000)
    });

    // Set in Redis
    await this.redis.setex(key, ttl, JSON.stringify(value));
  }

  // Cache with stale-while-revalidate
  async getStaleWhileRevalidate(
    key: string,
    fetcher: () => Promise<any>,
    ttl: number
  ): Promise<any> {
    const cached = await this.get(key, ttl);

    if (cached) {
      // Trigger background refresh if close to expiry
      if (this.shouldRefresh(key, ttl)) {
        this.refreshInBackground(key, fetcher, ttl);
      }
      return cached;
    }

    // Cache miss - fetch and store
    const fresh = await fetcher();
    await this.set(key, fresh, ttl);
    return fresh;
  }
}
```

---

## Mobile-First Architecture

### Adaptive Loading

```typescript
// src/utils/adaptive-loading.ts
class AdaptiveLoader {
  private quality: 'high' | 'medium' | 'low' = 'high';

  async detectQuality() {
    const connection = (navigator as any).connection;

    if (connection) {
      switch (connection.effectiveType) {
        case '4g':
          this.quality = 'high';
          break;
        case '3g':
          this.quality = 'medium';
          break;
        case '2g':
        default:
          this.quality = 'low';
      }
    }

    // Also check memory
    if (navigator.deviceMemory && navigator.deviceMemory < 4) {
      this.quality = 'low';
    }

    return this.quality;
  }

  getMapConfig() {
    switch (this.quality) {
      case 'high':
        return {
          maxZoom: 16,
          enable3D: true,
          tileQuality: 'high',
          particleEffects: true
        };
      case 'medium':
        return {
          maxZoom: 12,
          enable3D: false,
          tileQuality: 'medium',
          particleEffects: false
        };
      case 'low':
        return {
          maxZoom: 8,
          enable3D: false,
          tileQuality: 'low',
          particleEffects: false,
          simplifyGeometries: true
        };
    }
  }
}
```

### Offline Support

```typescript
// src/utils/offline-support.ts
class OfflineManager {
  private db: IDBDatabase | null = null;

  async initialize() {
    this.db = await openDB('worldmonitor', 1, {
      upgrade(db) {
        db.createObjectStore('news', { keyPath: 'id' });
        db.createObjectStore('map-data', { keyPath: 'key' });
        db.createObjectStore('user-preferences');
      }
    });
  }

  async cacheNews(news: any[]) {
    const tx = this.db!.transaction('news', 'readwrite');
    const store = tx.objectStore('news');

    for (const item of news) {
      await store.put(item);
    }
  }

  async getCachedNews(): Promise<any[]> {
    return this.db!.getAll('news');
  }

  async syncWhenOnline() {
    window.addEventListener('online', async () => {
      // Sync queued actions
      await this.syncQueue();

      // Refresh stale data
      await this.refreshData();
    });
  }
}
```

---

## Performance Optimization

### Bundle Optimization

```javascript
// vite.config.ts
export default defineConfig({
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          // ML models (heavy, lazy load)
          'ml': ['@xenova/transformers', 'onnxruntime-web'],

          // Map libraries
          'map': ['deck.gl', 'maplibre-gl'],

          // Chart/visualization
          'viz': ['d3', 'recharts'],

          // Utils
          'utils': ['lodash', 'date-fns']
        }
      }
    }
  },

  // Dynamic imports for heavy components
  optimizeDeps: {
    exclude: ['@xenova/transformers']
  }
});
```

### Lazy Loading Components

```typescript
// src/components/LazyPanel.ts
const HeavyComponent = lazy(() => import('./HeavyComponent'));

function LazyPanel() {
  return (
    <Suspense fallback={<LoadingSpinner />}>
      <HeavyComponent />
    </Suspense>
  );
}
```

---

**Next:** See [System Architecture](../architecture/01-SYSTEM-ARCHITECTURE.md) for high-level design.
