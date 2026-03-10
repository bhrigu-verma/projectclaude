# World Monitor - Complete Code Structure Mapping

## Overview

This document provides a comprehensive mapping of every file and folder in the World Monitor repository, explaining the purpose, functionality, and interactions of each component.

---

## Root Directory Structure

```
worldmonitor/
├── api/                    # Vercel Edge Functions (60+ endpoints)
├── src/                    # Main application source
├── src-tauri/              # Desktop application (Tauri/Rust)
├── data/                   # Static geographic data
├── docs/                   # Project documentation
├── scripts/                # Build and utility scripts
├── tests/                  # Test suites
├── public/                 # Static assets
├── .github/                # GitHub workflows
├── index.html              # Main entry HTML
├── settings.html           # Desktop settings UI
├── package.json            # Node dependencies
├── vite.config.ts          # Build configuration
├── tsconfig.json           # TypeScript configuration
├── vercel.json             # Deployment configuration
├── playwright.config.ts    # E2E testing config
└── .env.example            # Environment variable template
```

---

## API Directory (`api/`)

The `api/` directory contains 60+ Vercel Edge Functions that serve as the backend layer.

### Infrastructure Utilities

| File | Purpose | Key Functions |
|------|---------|---------------|
| `_cors.js` | CORS middleware | `corsHeaders`, `handleOptions` - Configures cross-origin headers for all endpoints |
| `_ip-rate-limit.js` | Rate limiting | `checkRateLimit`, `ipHash` - Prevents abuse with per-IP limits |
| `_upstash-cache.js` | Redis caching | `cacheFetch`, `cacheSet` - Distributed caching with Upstash Redis |
| `_cache-telemetry.js` | Cache analytics | Tracks hit rates, latency metrics |
| `cache-telemetry.js` | Telemetry endpoint | Exposes cache metrics for monitoring |
| `debug-env.js` | Debug endpoint | Environment variable inspection (dev only) |

### AI/ML Pipeline

| File | Purpose | Implementation |
|------|---------|----------------|
| `classify-event.js` | Event classification | Uses Groq LLM to classify geopolitical events into categories (conflict, economy, disaster, etc.) |
| `classify-batch.js` | Batch classification | Processes multiple events efficiently, includes queue management with circuit breaker pattern |
| `groq-summarize.js` | AI summarization | Primary LLM endpoint using Groq with Llama 3.1 8B |
| `openrouter-summarize.js` | Fallback AI | Secondary LLM via OpenRouter for redundancy |
| `temporal-baseline.js` | Anomaly detection | Welford's online algorithm for streaming mean/variance, 90-day rolling window stored in Redis |
| `fwdstart.js` | Scheduling | Time-based job scheduling for data fetching |

### Content Aggregation

| File | Purpose | Data Sources |
|------|---------|--------------|
| `rss-proxy.js` | RSS aggregation | Domain-allowlisted proxy for 150+ feeds with XML/JSON parsing |
| `gdelt-doc.js` | GDELT documents | Fetches and filters GDELT Global Knowledge Graph articles |
| `gdelt-geo.js` | GDELT geospatial | Geographic event data from GDELT with coordinate extraction |
| `hackernews.js` | HackerNews | Top stories and comments aggregation |
| `github-trending.js` | GitHub repos | Trending repositories by language |
| `youtube/embed.js` | YouTube embeds | Video embedding with privacy mode |
| `youtube/live.js` | Live streams | Real-time video stream status |
| `og-story.js` | Open Graph | Story metadata extraction from URLs |
| `story.js` | Story endpoint | Story content management |
| `tech-events.js` | Tech conferences | Conference and event listings |
| `arxiv.js` | Academic papers | arXiv preprint aggregation |

### Geopolitical Intelligence

| File | Purpose | Data Provider |
|------|---------|---------------|
| `acled.js` | Conflict data | Armed Conflict Location & Event Data Project |
| `acled-conflict.js` | Conflict analysis | ACLED with trend analysis |
| `ucdp.js` | Violence data | Uppsala Conflict Data Program |
| `ucdp-events.js` | UCDP events | Specific event details |
| `theater-posture.js` | Military posture | Theater-level military positioning |
| `nga-warnings.js` | NGA warnings | National Geospatial-Intelligence Agency alerts |
| `cyber-threats.js` | Security intel | Cyber threat intelligence aggregation |
| `country-intel.js` | Country analysis | Aggregated country-level intelligence |
| `risk-scores.js` | Risk calculation | Composite risk scoring algorithm |

### Financial Markets

| File | Purpose | Integration |
|------|---------|-------------|
| `yahoo-finance.js` | Stock data | Yahoo Finance API with caching |
| `coingecko.js` | Crypto prices | CoinGecko API for cryptocurrency |
| `stablecoin-markets.js` | Stablecoin data | USDT, USDC market monitoring |
| `polymarket.js` | Prediction markets | Polymarket prediction data |
| `finnhub.js` | Financial API | Finnhub for market data |
| `fred-data.js` | Economic indicators | Federal Reserve Economic Data |
| `worldbank.js` | World Bank data | WB development indicators |
| `macro-signals.js` | Macro analysis | Composite economic signals |
| `stock-index.js` | Index tracking | Major indices (S&P, NASDAQ, etc.) |
| `etf-flows.js` | ETF analysis | Exchange-traded fund flow data |

### Transportation & Tracking

| File | Purpose | Real-time |
|------|---------|-----------|
| `opensky.js` | Aircraft tracking | OpenSky Network ADS-B data |
| `ais-snapshot.js` | Maritime vessels | AIS vessel positions |
| `faa-status.js` | FAA alerts | Federal Aviation Administration |
| `wingbits/relay.js` | ADS-B tracking | WebSocket relay |
| `data/*` | Static data endpoints | GeoJSON data |
| `eia/*` | Energy data | Energy Information Administration |
| `pizzint/*` | Pizzini intelligence | Specialized monitoring |

### Environmental & Climate

| File | Purpose | Source |
|------|---------|--------|
| `earthquakes.js` | Seismic data | USGS earthquake feeds |
| `climate-anomalies.js` | Climate data | Temperature/precipitation anomalies |
| `firms-fires.js` | Fire detection | NASA FIRMS satellite data |
| `hapi.js` | Space physics | Heliophysics data |

### Humanitarian

| File | Purpose | Source |
|------|---------|--------|
| `unhcr-population.js` | Refugee data | UNHCR statistics |
| `worldpop-exposure.js` | Population risk | WorldPop exposure analysis |

### Service Management

| File | Purpose |
|------|---------|
| `service-status.js` | Health check endpoint |
| `version.js` | Version information |
| `download.js` | File download handler |
| `cloudflare-outages.js` | CF status monitoring |

### Testing

| File | Purpose |
|------|---------|
| `_cors.test.mjs` | CORS middleware tests |
| `cyber-threats.test.mjs` | Threat intel tests |

---

## Source Directory (`src/`)

### Main Application

| File | Purpose | Key Exports |
|------|---------|-------------|
| `App.ts` | Main application class | `App` class - orchestrates entire application lifecycle |

**App.ts Structure:**
```typescript
class App {
  // State Management
  private map: MapContainer | null = null;
  private panels: Record<string, Panel> = {};
  private newsPanels: Record<string, NewsPanel> = {};
  private mapLayers: MapLayers;
  private isMobile: boolean;
  private isDesktopApp: boolean;
  private isDestroyed = false;

  // Core Methods
  constructor(container: HTMLElement)           // Initialize app
  async init()                                  // Setup: DB, i18n, ML
  createPanels()                                // Instantiate UI panels
  setupSearchModal()                            // Configure search
  openCountryBriefByCode(code: string)          // Show country intel
  syncDataFreshnessWithLayers()                 // Data staleness sync
  destroy()                                     // Cleanup
}
```

### Bootstrap

| File | Purpose |
|------|---------|
| `bootstrap/chunk-reload.ts` | Hot module replacement handling for Vite |

### Components (`src/components/`)

#### Core UI Components

| Component | Purpose | Key Features |
|-----------|---------|--------------|
| `Panel.ts` | Base panel class | `render()`, `show()`, `hide()`, `destroy()` - Abstract base for all panels |
| `MapContainer.ts` | Map orchestrator | Coordinates deck.gl + MapLibre, layer management |
| `DeckGLMap.ts` | WebGL renderer | 3D globe, layers, picking, viewport management |
| `Map.ts` | Map abstraction | Unified interface for different map providers |
| `MapPopup.ts` | Popup manager | Info windows, tooltips on map |
| `VirtualList.ts` | Performance list | Renders 10K+ items efficiently, windowing technique |

#### News & Content Panels

| Component | Purpose | Data Source |
|-----------|---------|-------------|
| `NewsPanel.ts` | RSS news display | Aggregated feeds with categorization |
| `LiveNewsPanel.ts` | Real-time news | WebSocket updates, push notifications |
| `GdeltIntelPanel.ts` | GDELT analysis | Event clustering, trend visualization |
| `InsightsPanel.ts` | AI insights | LLM-generated summaries |
| `CascadePanel.ts` | Cascade analysis | Event cascade detection |
| `StoryModal.ts` | Story display | Full article view |

#### Intelligence Panels

| Component | Purpose | Metrics |
|-----------|---------|---------|
| `CIIPanel.ts` | Critical Infrastructure | CII score (0-100) |
| `StrategicPosturePanel.ts` | Military posture | Theater analysis |
| `StrategicRiskPanel.ts` | Risk assessment | Composite scoring |
| `IntelligenceGapBadge.ts` | Gap identification | Missing intelligence indicators |
| `UcdpEventsPanel.ts` | Violence tracking | UCDP event display |
| `GeoHubsPanel.ts` | Geographic hotspots | 1°×1° cell analysis |
| `PizzIntIndicator.ts` | Pizzini indicator | Specialized metric |

#### Country/Region Panels

| Component | Purpose | Granularity |
|-----------|---------|-------------|
| `CountryIntelModal.ts` | Country detail | National-level view |
| `CountryBriefPage.ts` | Country brief | Comprehensive country report |
| `CountryTimeline.ts` | Historical view | Time-series events |
| `StateBriefPanel.ts` | State detail | **India-specific** - State-level intelligence |
| `BorderSecurityPanel.ts` | Border monitoring | **India-specific** - LAC/LoC tracking |

#### Market & Finance Panels

| Component | Purpose | Data |
|-----------|---------|------|
| `MarketPanel.ts` | Stock markets | Real-time prices, charts |
| `EconomicPanel.ts` | Economic data | Indicators, trends |
| `MacroSignalsPanel.ts` | Macro analysis | Composite signals |
| `ETFFlowsPanel.ts` | ETF data | Flow analysis |
| `StablecoinPanel.ts` | Crypto stablecoins | USDT/USDC tracking |
| `PredictionPanel.ts` | Prediction markets | Polymarket data |
| `InvestmentsPanel.ts` | Investment tracking | FDI, funding rounds |

#### Tech-Specific Panels

| Component | Purpose | Data |
|-----------|---------|------|
| `TechEventsPanel.ts` | Conferences | Tech event listings |
| `TechHubsPanel.ts` | Tech centers | Global tech hubs |
| `TechReadinessPanel.ts` | Readiness index | Technology preparedness |
| `StartupEcosystemPanel.ts` | Startups | **India-specific** - Startup tracking |
| `CommunityWidget.ts` | Community | Developer community data |
| `RegulationPanel.ts` | Regulations | AI/tech regulation tracking |

#### Environmental Panels

| Component | Purpose | Source |
|-----------|---------|--------|
| `ClimateAnomalyPanel.ts` | Climate data | Temperature/precipitation |
| `SatelliteFiresPanel.ts` | Fire detection | NASA FIRMS |
| `DisplacementPanel.ts` | Population movement | UNHCR data |
| `PopulationExposurePanel.ts` | Risk exposure | WorldPop |
| `DisasterAlertPanel.ts` | Disaster alerts | **India-specific** - IMD/NDMA |

#### System & UI Components

| Component | Purpose |
|-----------|---------|
| `SearchModal.ts` | Global search (Cmd+K) - 20+ data types |
| `SignalModal.ts` | Signal detail view |
| `DownloadBanner.ts` | Desktop app promotion |
| `LanguageSelector.ts` | i18n language switching |
| `MobileWarningModal.ts` | Mobile experience warning |
| `RuntimeConfigPanel.ts` | Desktop runtime configuration |
| `ServiceStatusPanel.ts` | API status dashboard |
| `StatusPanel.ts` | System status |
| `VerificationChecklist.ts` | Data verification UI |
| `PlaybackControl.ts` | Historical playback controls |
| `LiveWebcamsPanel.ts` | Webcam feeds |
| `MonitorPanel.ts` | Generic monitoring |
| `components/index.ts` | Barrel export for all components |

---

## Configuration (`src/config/`)

### Variant System

| File | Purpose | Description |
|------|---------|-------------|
| `variant.ts` | Variant selector | Runtime variant detection from `VITE_VARIANT` env var or localStorage |
| `variants/base.ts` | Base configuration | Shared configuration across all variants |
| `variants/full.ts` | Full/World variant | Geopolitics, military, infrastructure |
| `variants/tech.ts` | Tech variant | Startups, AI, cybersecurity |
| `variants/finance.ts` | Finance variant | Markets, central banks, Gulf FDI |
| `variants/india.ts` | **India variant** | **NEW - South Asian geopolitics, Indian economy** |

### Data Configuration

| File | Purpose | Content |
|------|---------|---------|
| `countries.ts` | Country data | Boundaries, ISO codes, metadata |
| `entities.ts` | Entity definitions | Companies, organizations, key figures |
| `feeds.ts` | RSS feeds | 150+ feed URLs categorized by type |
| `geo.ts` | Geographic layers | Layer definitions, styles, visibility |
| `military.ts` | Military data | Bases, installations, facilities |
| `airports.ts` | Airport data | Major airports with coordinates |
| `ports.ts` | Port data | Maritime ports |
| `tech-companies.ts` | Tech companies | Company locations, metadata |
| `tech-geo.ts` | Tech geography | Tech hub definitions |
| `finance-geo.ts` | Finance geography | Financial centers |
| `gulf-fdi.ts` | Gulf FDI data | Gulf investment tracking |
| `markets.ts` | Market definitions | Stock exchanges, indices |
| `irradiators.ts` | Nuclear facilities | Research reactors, irradiators |
| `bases-expanded.ts` | Extended bases | Comprehensive military base data |
| `ai-datacenters.ts` | AI data centers | Global AI infrastructure |
| `ai-research-labs.ts` | AI labs | Research laboratory locations |
| `ai-regulations.ts` | AI regs | Regulation tracking config |
| `startup-ecosystems.ts` | Startups | Startup ecosystem definitions |
| `pipelines.ts` | Data pipelines | Data processing workflows |
| `panels.ts` | Panel config | Panel layouts, defaults |
| `beta.ts` | Beta features | Feature flags |
| `ml-config.ts` | ML configuration | Transformers.js settings |
| `index.ts` | Config barrel | Export all configs |

---

## Localization (`src/locales/`)

| File | Language | Script | Speakers | Status |
|------|----------|--------|----------|--------|
| `en.json` | English | Latin | Base | Complete |
| `ar.json` | Arabic | Arabic (RTL) | 274M | Complete |
| `ar.d.ts` | Arabic types | - | - | TypeScript |
| `de.json` | German | Latin | 95M | Complete |
| `es.json` | Spanish | Latin | 500M | Complete |
| `es.d.ts` | Spanish types | - | - | TypeScript |
| `fr.json` | French | Latin | 280M | Complete |
| `it.json` | Italian | Latin | 65M | Complete |
| `it.d.ts` | Italian types | - | - | TypeScript |
| `ja.json` | Japanese | Kanji/Hiragana | 125M | Complete |
| `nl.json` | Dutch | Latin | 25M | Complete |
| `nl.d.ts` | Dutch types | - | - | TypeScript |
| `pl.json` | Polish | Latin | 45M | Complete |
| `pl.d.ts` | Polish types | - | - | TypeScript |
| `pt.json` | Portuguese | Latin | 250M | Complete |
| `pt.d.ts` | Portuguese types | - | - | TypeScript |
| `ru.json` | Russian | Cyrillic | 260M | Complete |
| `ru.d.ts` | Russian types | - | - | TypeScript |
| `sv.json` | Swedish | Latin | 10M | Complete |
| `sv.d.ts` | Swedish types | - | - | TypeScript |
| `zh.json` | Chinese | Han | 1.1B | Complete |
| `zh.d.ts` | Chinese types | - | - | TypeScript |
| **NEW FOR INDIA** | | | | |
| `hi.json` | Hindi | Devanagari | 600M | **New** |
| `ta.json` | Tamil | Tamil | 75M | **New** |
| `te.json` | Telugu | Telugu | 85M | **New** |
| `bn.json` | Bengali | Bengali | 100M | **New** |
| `mr.json` | Marathi | Devanagari | 85M | **New** |
| `gu.json` | Gujarati | Gujarati | 60M | **New** |

---

## Desktop Application (`src-tauri/`)

| File | Purpose | Technology |
|------|---------|------------|
| `src/main.rs` | Tauri entry point | Rust |
| `Cargo.toml` | Rust dependencies | Cargo |
| `tauri.conf.json` | Tauri configuration | JSON |
| `tauri.tech.conf.json` | Tech variant config | JSON |
| `tauri.finance.conf.json` | Finance variant config | JSON |
| `sidecar/local-api-server.cjs` | Node.js API sidecar | Node.js |
| `sidecar/local-api-server.test.mjs` | Sidecar tests | Node.js |
| `capabilities/` | Tauri permissions | JSON configs |
| `icons/` | App icons | PNG/ICO |
| `gen/` | Generated files | Auto-generated |

**Sidecar Architecture:**
```
Tauri (Rust)
    |
    |-- WebView (Frontend)
    |
    |-- Node.js Sidecar (Port 46123)
        |-- Local API handlers
        |-- OS keychain access
        |-- File system operations
        |-- Cloud API fallback
```

---

## Data Assets (`data/`)

| Directory/File | Purpose | Format |
|---------------|---------|--------|
| `countries/` | Country boundaries | GeoJSON |
| `cables/` | Undersea cable routes | GeoJSON |
| `india/` | **NEW - India-specific data** | GeoJSON/JSON |
| `india/states.geojson` | State boundaries | GeoJSON |
| `india/districts.geojson` | District boundaries | GeoJSON |
| `india/lac.geojson` | Line of Actual Control | GeoJSON |
| `india/loc.geojson` | Line of Control | GeoJSON |
| `india/ib.geojson` | International Border | GeoJSON |
| `india/constituencies-ls.geojson` | Lok Sabha constituencies | GeoJSON |
| `india/constituencies-vs.geojson` | Vidhan Sabha constituencies | GeoJSON |
| `india/critical-infrastructure.json` | Nuclear, space, ports | JSON |
| `india/flood-prone-areas.geojson` | Flood zones | GeoJSON |
| `india/cyclone-zones.geojson` | Cyclone risk areas | GeoJSON |
| `india/seismic-zones.geojson` | Earthquake zones | GeoJSON |
| `cities/` | Major cities | GeoJSON |
| `airports/` | Airport data | GeoJSON |
| `ports/` | Port locations | GeoJSON |

---

## Scripts (`scripts/`)

| Script | Purpose | Usage |
|--------|---------|-------|
| `desktop-package.mjs` | Desktop build script | `npm run desktop:package:*` |
| `sync-desktop-version.mjs` | Version synchronization | Syncs versions between npm and Tauri |
| `ais-relay.cjs` | AIS WebSocket relay | Railway deployment |

---

## Tests (`tests/`)

| File | Purpose | Framework |
|------|---------|-----------|
| `map-harness.html` | Map visual regression | Playwright |
| `*.test.mjs` | Unit tests | Node Test Runner |
| `e2e/*.spec.ts` | E2E tests | Playwright |

---

## Configuration Files

### Build & Development

| File | Purpose | Key Configs |
|------|---------|-------------|
| `package.json` | Node dependencies | Scripts, dependencies, metadata |
| `vite.config.ts` | Vite configuration | Plugins, proxy rules, manual chunks |
| `tsconfig.json` | TypeScript | Compiler options, paths |
| `playwright.config.ts` | E2E testing | Test environments, devices |
| `vercel.json` | Deployment | Edge function config, routes |

### Vite Configuration Details

```typescript
// vite.config.ts key features
export default defineConfig({
  plugins: [
    // HTML variant transformation
    htmlVariantPlugin(),

    // YouTube dev server middleware
    youtubeLivePlugin(),

    // PWA configuration
    VitePWA({
      registerType: 'autoUpdate',
      workbox: {
        runtimeCaching: [
          { urlPattern: /map tiles/, handler: 'CacheFirst' },
          { urlPattern: /api\//, handler: 'NetworkFirst' }
        ]
      }
    })
  ],

  build: {
    rollupOptions: {
      input: {
        main: 'index.html',
        settings: 'settings.html'
      },
      manualChunks: {
        ml: ['@xenova/transformers', 'onnxruntime-web'],
        map: ['deck.gl', 'maplibre-gl'],
        d3: ['d3'],
        topojson: ['topojson-client']
      }
    }
  },

  server: {
    port: 3000,
    proxy: {
      // 50+ proxy rules for APIs
      '/api/rss-proxy': { target: '...' },
      '/api/gdelt': { target: '...' },
      // ...
    }
  }
});
```

---

## Summary Statistics

| Metric | Count |
|--------|-------|
| Total Files | 200+ |
| API Endpoints | 60+ |
| UI Components | 50+ |
| Data Sources | 35+ |
| Languages | 13 (19 with India) |
| RSS Feeds | 150+ |
| Code Lines (src/) | ~25,000 |
| Code Lines (api/) | ~15,000 |

---

## Next Steps for India Adaptation

1. **Create new files:**
   - `src/config/variants/india.ts`
   - `src/locales/hi.json`, `ta.json`, `te.json`, `bn.json`
   - `src/components/StateBriefPanel.ts`
   - `src/components/BorderSecurityPanel.ts`
   - `api/india/*` (10+ endpoints)

2. **Modify existing files:**
   - `src/config/variant.ts` - Add 'india' variant
   - `src/config/feeds.ts` - Add Indian news sources
   - `src/App.ts` - Add India panel initialization
   - `vite.config.ts` - Add India build target

3. **Add data files:**
   - `data/india/*` - GeoJSON boundaries, infrastructure

See [Modification Guide](../modification-guide/README.md) for detailed instructions.
