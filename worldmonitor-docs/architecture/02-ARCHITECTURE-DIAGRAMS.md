# India Monitor - Architecture Diagrams

## Visual System Architecture

This document provides comprehensive architecture diagrams for the India Monitor platform.

---

## 1. High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                        │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                         │
│  │   Web App    │  │  Desktop App │  │     PWA      │                         │
│  │  (Vite)      │  │   (Tauri)    │  │(Workbox)     │                         │
│  │              │  │              │  │              │                         │
│  │ • TypeScript │  │ • Rust Shell │  │ • Offline    │                         │
│  │ • React/Vue  │  │ • Node Sidecar│  │ • Cached     │                         │
│  │ • deck.gl    │  │ • Keychain   │  │ • Installable  │                         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘                         │
│         │                 │                  │                                  │
│         └─────────────────┴──────────────────┘                                  │
│                     │                                                           │
│         ┌───────────┴────────────┐                                              │
│         │  India Monitor UI      │                                              │
│         │  • StateBriefPanel     │                                              │
│         │  • BorderSecurityPanel │                                              │
│         │  • DisasterAlertPanel  │                                              │
│         │  • ElectionMonitor     │                                              │
│         │  • NSE Market Data     │                                              │
│         │  • Hindi/Devanagari    │                                              │
│         └───────────┬────────────┘                                              │
└─────────────────────┼───────────────────────────────────────────────────────────┘
                      │
                      │ HTTPS/HTTP2
                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         EDGE LAYER (Vercel Mumbai)                                │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Edge Functions (Serverless)                          │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  /api/india/* Endpoints                                         │   │   │
│  │  ├─────────────────────────────────────────────────────────────────┤   │   │
│  │  │  nse-data.js        | Stock market from NSE India              │   │   │
│  │  │  rbi-indicators.js  | Economic data from RBI                    │   │   │
│  │  │  border-alerts.js   | Security alerts from SATP/IDRW            │   │   │
│  │  │  state-data.js      | Demographics, GDP, leadership               │   │   │
│  │  │  election-results.js| ECI election data                         │   │   │
│  │  │  disaster-alerts.js | IMD/NDMA/NDC alerts                       │   │   │
│  │  │  news-aggregator.js | Indian news feeds                         │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                      │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  Global APIs (reused from World Monitor)                        │   │   │
│  │  ├─────────────────────────────────────────────────────────────────┤   │   │
│  │  │  groq-summarize.js    | AI classification                       │   │   │
│  │  │  classify-event.js      | Event categorization                   │   │   │
│  │  │  gdelt-geo.js         | Global event data                      │   │   │
│  │  │  yahoo-finance.js     | International markets                  │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │  Middleware                                                        │   │
│  │  ├─ CORS Handler (_cors.js)                                      │   │
│  │  ├─ Rate Limiting (_ip-rate-limit.js)                             │   │
│  │  └─ Cache Layer (_upstash-cache.js)                              │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                      │
                      │ REST/WebSocket
                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         DATA LAYER                                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │  Redis Cache (Upstash - Mumbai Region)                                │   │
│  │  ├─ Indian market data: 60s TTL                                       │   │
│  │  ├─ Border alerts: 300s TTL                                           │   │
│  │  ├─ State data: 86400s TTL                                            │   │
│  │  ├─ AI classifications: 86400s TTL                                    │   │
│  │  └─ Rate limiting counters                                            │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │  IndexedDB (Browser)                                                    │   │
│  │  ├─ Offline news articles                                               │   │
│  │  ├─ Cached state boundaries                                             │   │
│  │  ├─ User preferences                                                    │   │
│  │  └─ Historical snapshots                                                │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                      │
                      │ Various Protocols
                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL DATA SOURCES                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌────────────────┐    │
│  │    NSE India   │ │      RBI       │ │      IMD       │ │      ECI       │    │
│  │ (Stock Data)   │ │ (Economic)     │ │ (Weather)      │ │ (Elections)    │    │
│  │ www.nseindia   │ │ dbie.rbi.org   │ │ imd.gov.in     │ │ eci.gov.in     │    │
│  └────────────────┘ └────────────────┘ └────────────────┘ └────────────────┘    │
│                                                                                 │
│  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌────────────────┐    │
│  │      SATP      │ │     IDRW       │ │     NCS        │ │     NDMA       │    │
│  │ (Security)     │ │ (Defense)      │ │ (Earthquakes)  │ │ (Disasters)    │    │
│  │ satp.org       │ │ idrw.org       │ │ seismo.gov     │ │ ndma.gov       │    │
│  └────────────────┘ └────────────────┘ └────────────────┘ └────────────────┘    │
│                                                                                 │
│  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌────────────────┐    │
│  │   Yahoo Fin    │ │   CoinGecko    │ │    GDELT       │ │    OpenSky     │    │
│  │ (Global Mkt)   │ │ (Crypto)       │ │ (Global News)  │ │ (Aircraft)     │    │
│  └────────────────┘ └────────────────┘ └────────────────┘ └────────────────┘    │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Data Flow Diagram

### Border Alert Flow

```
External Sources
      │
      ├─▶ SATP Website
      │       │
      │       ├─▶ Web Scraping
      │       └─▶ Alert Detection
      │
      ├─▶ IDRW RSS Feed
      │       │
      │       ├─▶ RSS Proxy
      │       └─▶ XML Parsing
      │
      ├─▶ News Feeds
      │       │
      │       ├─▶ 150+ Sources
      │       └─▶ Keyword Filtering
      │
      ▼
┌─────────────────────────────────────┐
│   Alert Aggregation API              │
│   /api/india/border-alerts           │
│                                      │
│   ├─ Normalize format                │
│   ├─ Geocode locations               │
│   ├─ Classify severity               │
│   └─ Deduplicate                     │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│   Redis Cache                        │
│   Key: border:alerts:{type}         │
│   TTL: 300 seconds                   │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│   BorderSecurityPanel               │
│                                      │
│   ├─ Fetch cached alerts             │
│   ├─ Group by severity               │
│   ├─ Render alert cards              │
│   └─ Update map markers              │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│   User Interface                     │
│                                      │
│   ├─ Alert list with timestamps      │
│   ├─ Severity badges                 │
│   ├─ Map with alert locations        │
│   └─ Click to zoom                   │
└─────────────────────────────────────┘
```

---

## 3. Component Hierarchy

```
App (india variant)
│
├── MapContainer
│   ├── DeckGLMap
│   │   ├── BaseMapLayer (MapLibre)
│   │   ├── StateBoundariesLayer
│   │   ├── BorderLayer (LAC/LoC/IB)
│   │   ├── AlertMarkersLayer
│   │   └── InfrastructureLayer
│   └── MapPopup
│
├── StateBriefPanel
│   ├── Header (State name, CM, Governor)
│   ├── DemographicsSection
│   ├── EconomySection
│   ├── RecentIncidentsList
│   └── InfrastructureProjects
│
├── BorderSecurityPanel
│   ├── TabBar (LAC/LoC/IB)
│   ├── AlertSummary (counts by severity)
│   ├── AlertList
│   │   └── AlertCard (severity, timestamp, location)
│   └── MapIntegration
│
├── DisasterAlertPanel
│   ├── AlertFilters (type, severity)
│   ├── IMDSection
│   ├── NDMASection
│   └── NCSSection
│
├── ElectionMonitorPanel
│   ├── ElectionSelector
│   ├── ConstituencyMap
│   ├── ResultsTable
│   └── CoalitionTracker
│
├── MarketPanel (NSE variant)
│   ├── IndexTicker (NIFTY 50, SENSEX)
│   ├── StockSearch
│   ├── Watchlist
│   └── MarketDepth
│
├── NewsPanel
│   ├── NewsFilter (category, source)
│   ├── VirtualNewsList
│   └── NewsCard
│
└── SearchModal
    ├── SearchInput
    ├── ResultsList
    │   ├── StateResults
    │   ├── CityResults
    │   └── CompanyResults
    └── QuickActions
```

---

## 4. India Variant Configuration

```typescript
// Configuration Tree
indiaConfig
├── Identity
│   ├── id: "india"
│   ├── name: "India Monitor"
│   └── domain: "indiamonitor.in"
│
├── Localization
│   ├── defaultLanguage: "en"
│   ├── supportedLanguages: ["en", "hi", "ta", "te", "bn"]
│   ├── dateFormat: "DD-MM-YYYY"
│   ├── timeZone: "Asia/Kolkata"
│   └── numberingSystem: "indian"
│
├── Geographic
│   ├── defaultViewport
│   │   ├── latitude: 22.5937
│   │   ├── longitude: 78.9629
│   │   └── zoom: 4.5
│   └── bounds (India's bbox)
│
├── Features (enabled)
│   ├── borderMonitoring: true
│   ├── stateLevelDetail: true
│   ├── electionTracking: true
│   ├── disasterAlerts: true
│   └── startupTracking: true
│
├── Data Sources
│   ├── news: [toi, hindu, ie, et]
│   ├── financial: [nse, bse, rbi]
│   ├── geopolitical: [satp, idrw]
│   └── weather: [imd, skymet]
│
├── Panels (enabled)
│   ├── StateBriefPanel
│   ├── BorderSecurityPanel
│   ├── DisasterAlertPanel
│   ├── ElectionMonitorPanel
│   └── MarketPanel (NSE variant)
│
└── Map Layers
    ├── states
    ├── districts
    ├── lac
    ├── loc
    ├── nuclear_plants
    ├── space_centers
    └── major_ports
```

---

## 5. API Integration Patterns

### Request Flow with Caching

```
User Request
    │
    ▼
┌─────────────────────────────────────┐
│  Client Cache (60s)                  │
│  - In-memory                         │
│  - Session-based                     │
└──────────┬──────────────────────────┘
           │ HIT
           ▼
    ┌──────────────┐
    │ Return Data  │
    └──────────────┘
           │ MISS
           ▼
┌─────────────────────────────────────┐
│  Edge Function                       │
│  - CORS check                        │
│  - Rate limit check                  │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Redis Cache (Vercel)                │
│  - 60s TTL for market data           │
│  - 300s TTL for alerts               │
│  - 86400s TTL for state data         │
└──────────┬──────────────────────────┘
           │ HIT
           ▼
┌─────────────────────────────────────┐
│  Update Client Cache                 │
│  Return Data                         │
└─────────────────────────────────────┘
           │ MISS
           ▼
┌─────────────────────────────────────┐
│  Upstream API Call                   │
│  - NSE India                         │
│  - RBI Database                      │
│  - IMD RSS                           │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Process Response                    │
│  - Normalize data                    │
│  - Add metadata                      │
│  - Handle errors                     │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Update Caches                       │
│  - Redis (for others)                │
│  - Client (for current user)         │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Return to Client                    │
└─────────────────────────────────────┘
```

---

## 6. Security Architecture

```
Internet
    │
    ▼
┌─────────────────────────────────────┐
│  Cloudflare/Vercel Edge              │
│  - DDoS protection                   │
│  - WAF rules                         │
│  - SSL termination                   │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Rate Limiting Layer                 │
│  - Per-IP: 100 req/min             │
│  - Per-API key: 1000 req/min       │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  CORS Enforcement                    │
│  - Allowed origins only            │
│  - Preflight handling                │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Authentication (if required)       │
│  - API key validation              │
│  - Token-based auth                  │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Edge Function                       │
│  - Input validation                  │
│  - SQL injection prevention          │
│  - XSS protection                    │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Data Layer                          │
│  - Encrypted at rest (AES-256)     │
│  - TLS 1.3 in transit              │
│  - No PII logging                    │
└─────────────────────────────────────┘
```

---

## 7. Mobile-First Architecture

```
User Device
    │
    ├─▶ Network Detection
    │       ├─▶ 4G → High Quality
    │       ├─▶ 3G → Medium Quality
    │       └─▶ 2G → Low Quality
    │
    ▼
┌─────────────────────────────────────┐
│  Adaptive Loading                    │
│                                      │
│  4G Mode:                           │
│   - Full 3D maps                     │
│   - All data layers                  │
│   - Real-time streaming              │
│   - High-res images                  │
│                                      │
│  3G Mode:                           │
│   - Simplified maps                  │
│   - Key layers only                  │
│   - Polling instead of streaming     │
│   - Compressed images                │
│                                      │
│  2G Mode:                           │
│   - Text-only news                   │
│   - No maps (list view)              │
│   - Cached data only                 │
│   - Batch updates                    │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Resource Management                 │
│  - Memory monitoring                 │
│  - Battery-aware updates           │
│  - Background sync                   │
│  - Offline queue                     │
└─────────────────────────────────────┘
```

---

## 8. Data Residency Compliance

```
User Request (from India)
    │
    ▼
┌─────────────────────────────────────┐
│  Vercel Edge Network                 │
│  Mumbai Region (ap-south-1)        │
│  - Lowest latency                    │
│  - India data residency              │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Data Classification                 │
│                                      │
│   Personal Data → India only        │
│   ├─ User accounts                   │
│   ├─ Payment data                    │
│   └─ Usage analytics                 │
│                                      │
│   Public Data → Global CDN          │
│   ├─ News articles                   │
│   ├─ Map tiles                      │
│   └─ Static assets                  │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Storage Locations                   │
│                                      │
│   Primary: AWS Mumbai              │
│   Backup: AWS Hyderabad            │
│   CDN: CloudFront (cached)          │
│   Never: Outside India             │
└─────────────────────────────────────┘
```

---

## 9. Scaling Architecture

```
Current Load
    │
    ├─▶ 1,000 users/day
    │       │
    │       ├─▶ Single Edge Function
    │       ├─▶ Free Redis tier
    │       └─▶ No load balancer
    │
    └─▶ 10,000 users/day
            │
            ├─▶ Edge Functions auto-scale
            ├─▶ Upstash Pro (pay-as-you-go)
            ├─▶ CDN caching increased
            └─▶ Static asset optimization

Future Scale
    │
    └─▶ 100,000+ users/day
            │
            ├─▶ Vercel Pro plan
            ├─▶ Dedicated Redis cluster
            ├─▶ Multi-region CDN
            ├─▶ Database sharding (if needed)
            └─▶ Load balancing across regions
```

---

## 10. Deployment Pipeline

```
Developer
    │
    ▼
┌─────────────────────────────────────┐
│  Local Development                   │
│  npm run dev:india                   │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Git Push                            │
│  git push origin main              │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  GitHub Actions                      │
│  ├─ Type checking                    │
│  ├─ Linting                          │
│  ├─ Unit tests                       │
│  └─ Build verification               │
└──────────┬──────────────────────────┘
           │ Pass
           ▼
┌─────────────────────────────────────┐
│  Vercel Preview                      │
│  https://india-monitor-git-*       │
└──────────┬──────────────────────────┘
           │ Approved
           ▼
┌─────────────────────────────────────┐
│  Production Deploy                   │
│  vercel --prod                     │
│  https://indiamonitor.in           │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  Post-Deploy                         │
│  ├─ Smoke tests                      │
│  ├─ Health checks                    │
│  ├─ Performance monitoring           │
│  └─ Rollback if issues             │
└─────────────────────────────────────┘
```

---

**Diagrams created with ASCII art for portability**
**Version: 1.0**
**For visual diagrams, use tools like Draw.io, Lucidchart, or Mermaid**
