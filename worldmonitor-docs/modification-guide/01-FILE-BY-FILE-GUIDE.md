# File-by-File Modification Guide for India Monitor

This document provides specific technical instructions for modifying each file in the World Monitor codebase to create the India Monitor variant.

---

## Quick Reference

| Category | Files | Status |
|----------|-------|--------|
| New Config | `india.ts` | Create |
| New Components | 6 panels | Create |
| New APIs | 10 endpoints | Create |
| New Locales | 6 languages | Create |
| Modified | 6 core files | Edit |
| Data Files | 10+ GeoJSON | Create |

---

## New Files to Create

### 1. Configuration: `src/config/variants/india.ts`

```typescript
import { baseConfig } from './base';

export const indiaConfig = {
  ...baseConfig,
  id: 'india',
  name: 'India Monitor',
  domain: 'indiamonitor.in',
  defaultLanguage: 'en',
  supportedLanguages: ['en', 'hi', 'ta', 'te', 'bn'],
  currency: 'INR',
  dateFormat: 'DD-MM-YYYY',
  defaultViewport: {
    latitude: 22.5937,
    longitude: 78.9629,
    zoom: 4.5
  },
  features: {
    borderMonitoring: true,
    stateLevelDetail: true,
    electionTracking: true
  }
};
```

### 2. Components to Create

#### `src/components/StateBriefPanel.ts`
- **Purpose:** State-level intelligence display
- **Features:** CM/Governor info, GDP, population, literacy, infrastructure projects
- **Depends on:** Panel base class, india-formats utils

#### `src/components/BorderSecurityPanel.ts`
- **Purpose:** LAC/LoC/IB monitoring
- **Features:** Real-time alerts, severity classification, map integration
- **Data source:** `/api/india/border-alerts`

#### `src/components/DisasterAlertPanel.ts`
- **Purpose:** IMD/NDMA/NDC alerts
- **Features:** Color-coded alerts, geographic visualization
- **Sources:** IMD, NCS, NDMA

#### `src/components/ElectionMonitorPanel.ts`
- **Purpose:** Constituency-level election tracking
- **Features:** Real-time results, historical data, coalition tracking
- **Data:** ECI (Election Commission of India)

### 3. API Endpoints to Create

#### `api/india/nse-data.js`
- **Method:** GET
- **Query params:** `symbol`, `index`
- **Cache:** 60 seconds
- **Source:** nseindia.com/api

#### `api/india/rbi-indicators.js`
- **Method:** GET
- **Returns:** repo rate, inflation, forex reserves, GDP
- **Cache:** 1 hour
- **Source:** dbie.rbi.org.in

#### `api/india/border-alerts.js`
- **Method:** GET
- **Query params:** `border` (lac/loc/ib), `severity`
- **Cache:** 5 minutes
- **Sources:** SATP, IDRW, news aggregation

#### `api/india/state-data.js`
- **Method:** GET
- **Query params:** `code` (e.g., MH, TN), `all`
- **Returns:** State demographics, GDP, leadership, major cities
- **Cache:** 24 hours

### 4. Localization Files

Create these locale files in `src/locales/`:

| File | Language | Status |
|------|----------|--------|
| `hi.json` | Hindi | Priority P0 |
| `ta.json` | Tamil | Priority P1 |
| `te.json` | Telugu | Priority P1 |
| `bn.json` | Bengali | Priority P1 |
| `mr.json` | Marathi | Priority P2 |
| `gu.json` | Gujarati | Priority P2 |

---

## Existing Files to Modify

### 1. `src/config/variant.ts`

**Change:** Add 'india' to valid variants array

```typescript
// Line ~15
- const validVariants = ['full', 'tech', 'finance'];
+ const validVariants = ['full', 'tech', 'finance', 'india'];
```

### 2. `src/config/feeds.ts`

**Add:** India news feeds configuration

```typescript
// Add at end of file
export const indiaFeeds = {
  national: [
    'https://timesofindia.indiatimes.com/rssfeedstopstories.cms',
    'https://www.thehindu.com/news/national/feeder/default.rss',
    'https://indianexpress.com/feed/',
    'https://economictimes.indiatimes.com/rssfeedstopstories.cms'
  ],
  business: [...],
  defense: [...],
  regional: { hi: [...], ta: [...], te: [...], bn: [...] }
};
```

### 3. `src/App.ts`

**Modify:** `createPanels()` method to include India variant

```typescript
private createPanels() {
  const variant = this.detectVariant();

  switch(variant) {
    case 'india':
      this.panels.stateBrief = new StateBriefPanel(this.container);
      this.panels.borderSecurity = new BorderSecurityPanel(this.container);
      this.panels.disasterAlerts = new DisasterAlertPanel(this.container);
      this.panels.market = new MarketPanel(this.container, { exchange: 'nse' });
      break;
    // ... other cases
  }
}
```

### 4. `src/components/SearchModal.ts`

**Add:** India search sources

```typescript
// In setup method
if (this.variant === 'india') {
  this.searchSources.push(
    { id: 'india_state', name: 'States', handler: this.searchStates },
    { id: 'india_city', name: 'Cities', handler: this.searchCities },
    { id: 'india_constituency', name: 'Constituencies', handler: this.searchConstituencies }
  );
}
```

### 5. `vite.config.ts`

**Add:** India variant build configuration

```typescript
// In scripts section
"dev:india": "VITE_VARIANT=india vite",
"build:india": "VITE_VARIANT=india vite build",
"test:e2e:india": "VITE_VARIANT=india playwright test"
```

### 6. `package.json`

**Add:** India variant npm scripts

```json
{
  "scripts": {
    "dev:india": "VITE_VARIANT=india vite",
    "build:india": "VITE_VARIANT=india tsc && VITE_VARIANT=india vite build",
    "desktop:build:india": "VITE_VARIANT=india VITE_DESKTOP_RUNTIME=1 tauri build"
  }
}
```

---

## Data Files

### GeoJSON Files to Create in `data/india/`

1. **states.geojson** - State boundaries with metadata
2. **districts.geojson** - District boundaries (simplified)
3. **lac.geojson** - Line of Actual Control (India-China)
4. **loc.geojson** - Line of Control (Kashmir)
5. **ib.geojson** - International Border (Pakistan)
6. **constituencies-ls.geojson** - Lok Sabha (543 constituencies)
7. **flood-prone.geojson** - Flood zones from CWC
8. **cyclone-zones.geojson** - Cyclone risk areas from IMD
9. **seismic-zones.geojson** - Earthquake zones (Zone II-V)

### JSON Data Files

1. **critical-infrastructure.json** - Nuclear plants, space centers, major ports
2. **smart-cities.json** - 100 smart cities list
3. **railway-network.json** - Major routes and stations
4. **airports.json** - Airport locations and details

---

## Testing Checklist

### Unit Tests
- [ ] Number formatting (lakh/crore)
- [ ] Date formatting (DD-MM-YYYY)
- [ ] Currency formatting (INR)
- [ ] State data API
- [ ] Border alerts API

### E2E Tests
- [ ] India variant loads correctly
- [ ] State brief panel opens
- [ ] Border security alerts display
- [ ] Hindi locale switches correctly
- [ ] Mobile responsiveness (2G/3G simulation)

### Integration Tests
- [ ] NSE API integration
- [ ] RBI indicators API
- [ ] IMD weather data
- [ ] News feed aggregation

---

## Migration Steps

### Phase 1: Configuration (Week 1)
1. Create `src/config/variants/india.ts`
2. Modify `src/config/variant.ts`
3. Add India feeds to `src/config/feeds.ts`
4. Create locale files

### Phase 2: Core Features (Weeks 2-3)
1. Create `StateBriefPanel.ts`
2. Create `BorderSecurityPanel.ts`
3. Create API endpoints
4. Add GeoJSON data files

### Phase 3: Advanced Features (Weeks 4-5)
1. Create `ElectionMonitorPanel.ts`
2. Create `DisasterAlertPanel.ts`
3. Integrate financial APIs (NSE/BSE)
4. Add search functionality

### Phase 4: Polish (Week 6)
1. Mobile optimization
2. Performance testing
3. Localization testing
4. Documentation

---

## Code Snippets

### Indian Number Format
```typescript
export function formatIndianNumber(num: number): string {
  const str = num.toString();
  const last3 = str.slice(-3);
  const other = str.slice(0, -3);
  return other.replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + last3;
}
// 1234567 -> 12,34,567
```

### State API Response Format
```typescript
{
  code: 'MH',
  name: 'Maharashtra',
  nameHi: 'महाराष्ट्र',
  capital: 'Mumbai',
  cm: 'Eknath Shinde',
  population: 125000000,
  gdp: 3500000, // crores
  literacyRate: 84.8
}
```

### Border Alert Format
```typescript
{
  id: 'lac-2024-001',
  borderType: 'lac',
  severity: 'high',
  type: 'incursion',
  title: 'Chinese troops detected near Pangong Tso',
  coordinates: { lat: 33.7, lng: 78.5 },
  timestamp: '2024-02-15T08:30:00Z'
}
```

---

## Troubleshooting

### Common Issues

1. **NSE API returns 403**
   - Add proper User-Agent header
   - Include Referer header
   - Use session cookies if needed

2. **GeoJSON files too large**
   - Simplify geometries using mapshaper
   - Use topology-preserving simplification
   - Split into regional files

3. **RSS feeds not updating**
   - Check CORS proxy configuration
   - Verify feed URLs are accessible
   - Check cache TTL settings

---

**Next:** See [API Reference](../api-reference/README.md) for complete endpoint documentation.
