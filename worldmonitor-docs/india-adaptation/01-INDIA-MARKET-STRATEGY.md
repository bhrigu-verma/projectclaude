# India Monitor - Comprehensive Market Adaptation Strategy

## Executive Summary

This document provides a complete technical roadmap for adapting World Monitor for the Indian market, creating **India Monitor** - a specialized variant focused on South Asian geopolitics, Indian economy, state-level monitoring, and India-specific infrastructure.

**Key Differentiators:**
- First unified platform combining security, economy, infrastructure, and geopolitics for India
- Real-time data from 150+ Indian and international sources
- 3D visualization of India's complex borders (LAC, LoC, IB) and critical infrastructure
- State-level granularity (28 states + 8 Union Territories)
- Constituency-level election tracking
- Mobile-first design for Indian connectivity conditions

---

## Table of Contents
1. [Market Analysis](#market-analysis)
2. [Localization Strategy](#localization-strategy)
3. [Data Sources Integration](#data-sources-integration)
4. [Feature Specifications](#feature-specifications)
5. [Compliance Requirements](#compliance-requirements)
6. [Technical Implementation](#technical-implementation)
7. [Monetization Strategy](#monetization-strategy)
8. [Competitive Analysis](#competitive-analysis)

---

## Market Analysis

### Why India Needs India Monitor

#### 1. Geopolitical Significance
- **Nuclear power** with complex relationships
- **Border tensions** with China (LAC) and Pakistan (LoC)
- **Regional influence** over Nepal, Bangladesh, Myanmar, Sri Lanka, Bhutan, Maldives
- **Strategic location** in Indian Ocean (sea lanes, chokepoints)
- **Quad membership** (US, Japan, Australia, India)

#### 2. Economic Growth
- **Fastest-growing major economy** (6-7% GDP growth)
- **5th largest economy** by GDP (nominal)
- **Unique market dynamics**: UPI revolution, digital payments explosion
- **Infrastructure boom**: $1.4T National Infrastructure Pipeline
- **Manufacturing push**: PLI schemes, Make in India

#### 3. Security Concerns
- **Border security**: 15,000+ km of complex borders
- **Internal security**: Naxalism, insurgency in Northeast
- **Maritime security**: 7,500 km coastline, piracy threats
- **Cyber threats**: Increasing state-sponsored attacks
- **Terrorism**: Cross-border and homegrown threats

#### 4. Infrastructure Scale
- **PM Gati Shakti**: Master plan for multimodal connectivity
- **Dedicated Freight Corridors**: 2,800 km under construction
- **Smart Cities Mission**: 100 cities being developed
- **Bharatmala**: 83,677 km of highways
- **Sagarmala**: Port-led development

#### 5. Tech Ecosystem
- **2nd largest startup ecosystem** (after US)
- **Unicorn tracker**: 100+ unicorns
- **IT/BPM hub**: $245B industry
- **Digital India**: 850M internet users
- **AI adoption**: Rapid growth in AI/ML

#### 6. Data Sovereignty
- **DPDP Act 2023**: Mandates data localization
- **CERT-In guidelines**: Security incident reporting
- **RBI regulations**: Payment data must be in India
- **Strategic sectors**: Defense, nuclear, space data sensitivity

---

## Localization Strategy

### Language Support

#### Priority Matrix

| Priority | Language | Code | Speakers | Regions | Implementation |
|----------|----------|------|----------|---------|----------------|
| P0 | English | `en` | 125M | Pan-India | Base language |
| P0 | Hindi | `hi` | 600M | North, Central | **Primary Indic** |
| P1 | Tamil | `ta` | 75M | Tamil Nadu, Sri Lanka | Complete |
| P1 | Telugu | `te` | 85M | Andhra Pradesh, Telangana | Complete |
| P1 | Bengali | `bn` | 100M | West Bengal, Bangladesh | Complete |
| P2 | Marathi | `mr` | 85M | Maharashtra | Complete |
| P2 | Gujarati | `gu` | 60M | Gujarat | Complete |
| P3 | Kannada | `kn` | 50M | Karnataka | Phase 2 |
| P3 | Malayalam | `ml` | 38M | Kerala | Phase 2 |
| P3 | Punjabi | `pa` | 30M | Punjab | Phase 2 |

#### Localization Implementation

```typescript
// src/config/india-locales.ts
export const indiaLocaleConfig = {
  // Primary languages for launch
  launchLanguages: ['en', 'hi', 'ta', 'te', 'bn'],

  // RTL not needed for Indic scripts
  rtlLanguages: [],

  // Font requirements
  fonts: {
    hi: ['Noto Sans Devanagari', 'Mukta'],
    ta: ['Noto Sans Tamil', 'Hind Madurai'],
    te: ['Noto Sans Telugu', 'Hind Guntur'],
    bn: ['Noto Sans Bengali', 'Hind Siliguri'],
    mr: ['Noto Sans Devanagari', 'Mukta'],
    gu: ['Noto Sans Gujarati', 'Hind Vadodara']
  },

  // Date/Time formats
  dateFormat: 'DD-MM-YYYY', // Indian standard
  timeFormat: '12h', // 12-hour format with AM/PM
  timezone: 'Asia/Kolkata', // IST (UTC+5:30)

  // Number formats
  numberingSystem: 'indian', // lakh, crore
  currency: {
    code: 'INR',
    symbol: '₹',
    format: 'en-IN'
  }
};
```

#### Indian Number Formatting

```typescript
// src/utils/india-formats.ts
export const indiaFormats = {
  /**
   * Format number in Indian style (lakh, crore)
   * Example: 1234567 → 12,34,567
   */
  formatIndianNumber(num: number): string {
    if (num === 0) return '0';

    const absNum = Math.abs(num);
    const parts = absNum.toString().split('.');
    const wholePart = parts[0];
    const decimalPart = parts[1] || '';

    // Last 3 digits
    const lastThree = wholePart.slice(-3);
    const otherNumbers = wholePart.slice(0, -3);

    let result = '';
    if (otherNumbers !== '') {
      result = otherNumbers.replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + lastThree;
    } else {
      result = lastThree;
    }

    if (decimalPart) {
      result += '.' + decimalPart;
    }

    return num < 0 ? '-' + result : result;
  },

  /**
   * Format large numbers in words
   * Example: 1500000 → 15 Lakh
   */
  formatIndianWords(num: number): string {
    if (num < 100000) {
      return this.formatIndianNumber(num);
    } else if (num < 10000000) {
      return (num / 100000).toFixed(2) + ' Lakh';
    } else if (num < 1000000000) {
      return (num / 10000000).toFixed(2) + ' Crore';
    } else {
      return (num / 1000000000).toFixed(2) + ' Arab';
    }
  },

  /**
   * Format currency in INR
   */
  formatINR(amount: number): string {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      minimumFractionDigits: 0,
      maximumFractionDigits: 2
    }).format(amount);
  },

  /**
   * Format date in Indian standard
   */
  formatIndianDate(date: Date): string {
    const day = String(date.getDate()).padStart(2, '0');
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const year = date.getFullYear();
    return `${day}-${month}-${year}`;
  },

  /**
   * Format time in IST
   */
  formatIST(timestamp: string | Date): string {
    const date = typeof timestamp === 'string' ? new Date(timestamp) : timestamp;
    return date.toLocaleString('en-IN', {
      timeZone: 'Asia/Kolkata',
      hour12: true,
      day: '2-digit',
      month: 'short',
      hour: '2-digit',
      minute: '2-digit'
    }) + ' IST';
  }
};
```

---

## Data Sources Integration

### Indian News Sources

#### National News (English)

| Source | RSS Feed | Priority | Categories |
|--------|----------|----------|------------|
| Times of India | `rssfeedstopstories.cms` | P0 | General, Politics |
| The Hindu | `feeder/default.rss` | P0 | National, International |
| Indian Express | `feed/` | P0 | Politics, Opinion |
| Hindustan Times | `rss/topnews/rssfeed.xml` | P0 | General |
| NDTV | `NDTV-Latest-News` | P0 | Breaking |
| India Today | `rss` | P1 | Politics |
| The Wire | `feed` | P1 | Investigative |
| Scroll.in | `feed` | P1 | Culture, Politics |

#### Business/Financial News

| Source | RSS Feed | Priority | Focus |
|--------|----------|----------|-------|
| Economic Times | `rssfeedstopstories.cms` | P0 | Economy, Markets |
| Live Mint | `rss/latestnews` | P0 | Business |
| Business Standard | `rss/latest.rss` | P0 | Corporate |
| Moneycontrol | `rss/latestnews.xml` | P0 | Markets |
| Financial Express | `feed` | P1 | Economy |

#### Regional Language News

| Language | Source | RSS Feed |
|----------|--------|----------|
| Hindi | OneIndia Hindi | `hindi-news.xml` |
| Hindi | BBC Hindi | `hindi.rss` |
| Hindi | Aaj Tak | `feed` |
| Tamil | OneIndia Tamil | `tamil-news.xml` |
| Tamil | Dinamalar | `rss` |
| Telugu | OneIndia Telugu | `telugu-news.xml` |
| Telugu | Eenadu | `feed` |
| Bengali | OneIndia Bengali | `bengali-news.xml` |
| Bengali | Anandabazar | `feed` |

#### Defense/Security News

| Source | RSS Feed | Priority |
|--------|----------|----------|
| IDRW (Indian Defence Research Wing) | `feed/` | P0 |
| Defense News India | `feed/` | P0 |
| StratNews Global | `feed/` | P0 |
| The Print - Security | `category/security/feed/` | P1 |
| IDSA | `rss/` | P1 |

#### Government Sources

| Source | RSS Feed | Type |
|--------|----------|------|
| PIB (Press Information Bureau) | `pib_press_release.xml` | Official |
| MyGov | `feed/` | Citizen engagement |
| NIC | `feed/` | e-Governance |

### Indian Data APIs

#### Financial Markets

| Data Type | API Source | Endpoint | Rate Limit |
|-----------|-----------|----------|------------|
| NSE Stocks | NSE India | `nseindia.com/api` | 100/min |
| BSE Stocks | BSE India | `bseindia.com/api` | 100/min |
| Kite Connect | Zerodha | `kite.trade` | 1000/day |
| Mutual Funds | AMFI | `amfiindia.com` | - |

#### Economic Indicators

| Indicator | Source | API/Scrape |
|-----------|--------|------------|
| Repo Rate | RBI | `rbi.org.in` |
| Inflation (CPI) | MOSPI | `mospi.gov.in` |
| Forex Reserves | RBI | `rbi.org.in` |
| GDP Data | MOSPI | `mospi.gov.in` |
| IIP | MOSPI | `mospi.gov.in` |

#### Geopolitical/Security

| Data | Source | Method |
|------|--------|--------|
| Conflict Data | SATP | Web scraping |
| Border Incidents | IDRW | RSS + Scraping |
| Cyber Threats | CERT-In | API (restricted) |

#### Weather/Disaster

| Data | Source | API |
|------|--------|-----|
| Weather | IMD | `imd.gov.in/api` |
| Earthquakes | NCS | `seismo.gov.in` |
| Flood Alerts | CWC | `cwc.gov.in` |
| Cyclone Alerts | IMD | `imd.gov.in` |
| Disaster Alerts | NDMA | `ndma.gov.in` |

#### Election Data

| Data | Source | API |
|------|--------|-----|
| Election Results | ECI | `eci.gov.in` |
| Candidate Info | ADR | `adrindia.org` |
| Constituency Maps | ECI | GeoJSON |

### API Implementation Examples

```javascript
// api/india/nse-data.js
import { corsHeaders } from '../_cors';
import { cacheFetch } from '../_upstash-cache';

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', corsHeaders.origin);

  const { symbol, index } = req.query;

  try {
    const cacheKey = `nse:${symbol || index || 'nifty50'}`;

    // Check cache
    const cached = await cacheFetch(cacheKey);
    if (cached) return res.json(cached);

    // Fetch from NSE
    const nseUrl = symbol
      ? `https://www.nseindia.com/api/quote-equity?symbol=${symbol}`
      : `https://www.nseindia.com/api/equity-stockIndices?index=${index || 'NIFTY 50'}`;

    const response = await fetch(nseUrl, {
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; IndiaMonitor/1.0)',
        'Accept': 'application/json',
      },
    });

    if (!response.ok) throw new Error(`NSE error: ${response.status}`);

    const data = await response.json();

    // Cache for 60 seconds (market data is volatile)
    await cacheFetch(cacheKey, data, 60);

    return res.json(data);
  } catch (error) {
    console.error('NSE fetch error:', error);
    return res.status(500).json({ error: error.message });
  }
}
```

```javascript
// api/india/rbi-indicators.js
export default async function handler(req, res) {
  try {
    // RBI Database on Indian Economy (DBIE)
    const dbieUrl = 'https://dbie.rbi.org.in/DBIE/dbie.rbi?site=statistics';

    const indicators = {
      repoRate: await fetchRepoRate(),
      reverseRepoRate: await fetchReverseRepoRate(),
      inflation: await fetchCPI(),
      forexReserves: await fetchForexReserves(),
      m3Growth: await fetchM3Growth(),
      bankCredit: await fetchBankCredit(),
      lastUpdated: new Date().toISOString()
    };

    return res.json(indicators);
  } catch (error) {
    return res.status(500).json({ error: error.message });
  }
}

async function fetchRepoRate() {
  // Scrape from RBI website or use their API
  // Returns current repo rate and history
}
```

---

## Feature Specifications

### 1. State Brief Panel

**Purpose:** Provide state-level intelligence similar to Country Brief

**Features:**
- Chief Minister and Governor information
- State GDP, population, literacy rate
- Law and order statistics
- Infrastructure projects status
- Recent security incidents
- Regional news aggregation

**Data Model:**
```typescript
interface StateData {
  code: string;              // ISO 3166-2:IN (e.g., 'MH', 'TN')
  name: string;
  nameLocal: string;         // Local language name
  capital: string;

  // Leadership
  cm: string;                // Chief Minister
  cmParty: string;           // Political party
  governor: string;

  // Demographics
  population: number;
  area: number;              // km²
  literacyRate: number;      // Percentage
  sexRatio: number;          // Females per 1000 males

  // Economy
  gdp: number;               // In crores
  gdpGrowth: number;         // Percentage
  perCapitaIncome: number;

  // Infrastructure
  infrastructureScore: number;  // 0-100
  highwayLength: number;     // km
  railwayLength: number;     // km
  airportCount: number;
  portCount: number;

  // Security
  crimeRate: number;         // Per 100,000
  recentIncidents: Incident[];

  // Projects
  projects: InfrastructureProject[];
}
```

### 2. Border Security Panel

**Purpose:** Monitor India's complex borders with real-time alerts

**Border Types:**
- **LAC (Line of Actual Control)**: India-China border (3,488 km)
- **LoC (Line of Control)**: India-Pakistan border in Kashmir (740 km)
- **IB (International Border)**: India-Pakistan border (Punjab, Rajasthan) (1,048 km)
- **Other borders**: Nepal, Bhutan, Bangladesh, Myanmar

**Features:**
- Real-time incident alerts
- Troop movement tracking (satellite imagery indicators)
- Infrastructure development monitoring
- Historical conflict data
- Border post status

**Alert Categories:**
```typescript
interface BorderAlert {
  id: string;
  borderType: 'lac' | 'loc' | 'ib' | 'nepal' | 'bhutan' | 'bangladesh' | 'myanmar';
  severity: 'critical' | 'high' | 'medium' | 'low';
  type: 'incursion' | 'ceasefire_violation' | 'infrastructure' | 'troop_movement' | 'skirmish';
  title: string;
  description: string;
  coordinates: { lat: number; lng: number };
  location: string;
  timestamp: string;
  sources: NewsSource[];
  images?: string[];  // Satellite imagery
  status: 'active' | 'resolved' | 'ongoing';
}
```

### 3. Election Monitor Panel

**Purpose:** Track Indian elections at constituency level

**Election Types:**
- Lok Sabha (National)
- Vidhan Sabha (State)
- Municipal
- Panchayat

**Features:**
- Real-time results (on election day)
- Constituency-level maps
- Candidate information
- Historical results
- Coalition tracking
- Swing analysis

**Data Model:**
```typescript
interface ElectionData {
  type: 'lok_sabha' | 'vidhan_sabha';
  year: number;
  state?: string;           // For state elections

  constituencies: Constituency[];

  alliances: Alliance[];
  nationalTrend: Trend;
}

interface Constituency {
  code: string;
  name: string;
  state: string;
  candidates: Candidate[];
  result?: Candidate;       // Winner
  margin?: number;
  turnout?: number;
  previousWinner?: Candidate;
  swing?: number;
}
```

### 4. Disaster Alert Panel

**Purpose:** Monitor natural disasters and emergency alerts

**Alert Sources:**
- IMD (India Meteorological Department)
- NDMA (National Disaster Management Authority)
- NCS (National Center for Seismology)
- CWC (Central Water Commission)

**Disaster Types:**
- Cyclones
- Floods
- Earthquakes
- Heatwaves
- Cold waves
- Thunderstorms
- Tsunami warnings

**Features:**
- Color-coded alerts (Green/Yellow/Orange/Red)
- Geographic visualization
- SMS/Notification integration
- Preparedness guidelines
- Historical disaster data

### 5. Startup Ecosystem Panel

**Purpose:** Track India's startup ecosystem

**Metrics:**
- Funding rounds (daily/weekly/monthly)
- Unicorn tracking (current: 100+)
- Sector-wise breakdown
- City-wise distribution
- IPO pipeline

**Data Sources:**
- Tracxn
- Inc42
- YourStory
- Startup India

**Data Model:**
```typescript
interface StartupEcosystem {
  totalStartups: number;
  unicorns: Unicorn[];
  recentFunding: FundingRound[];
  sectorDistribution: SectorStats[];
  cityDistribution: CityStats[];
}

interface FundingRound {
  company: string;
  amount: number;           // USD
  currency: 'USD' | 'INR';
  series: string;
  investors: string[];
  date: string;
  sector: string;
}
```

### 6. Railway Monitor Panel

**Purpose:** Track Indian Railways - critical infrastructure

**Features:**
- Train running status
- Route visualization
- Incident tracking (accidents, derailments)
- Infrastructure projects (Vande Bharat, bullet train)
- Freight operations

**Data Sources:**
- NTES (National Train Enquiry System)
- Indian Railways API
- RailRadar (unofficial)

### 7. Critical Infrastructure Layer

**Facilities to Track:**

```typescript
const criticalInfrastructure = {
  nuclear: [
    { name: 'Kudankulam', state: 'Tamil Nadu', type: 'npp', capacity: '2000 MW' },
    { name: 'Tarapur', state: 'Maharashtra', type: 'npp', capacity: '1400 MW' },
    { name: 'Rawatbhata', state: 'Rajasthan', type: 'npp', capacity: '1180 MW' },
    { name: 'Kakrapar', state: 'Gujarat', type: 'npp', capacity: '1840 MW' },
    { name: 'Kalpakkam', state: 'Tamil Nadu', type: 'research' },
    { name: 'BARC', state: 'Maharashtra', type: 'research' }
  ],

  space: [
    { name: 'Sriharikota', state: 'Andhra Pradesh', type: 'launch_center' },
    { name: 'Thumba', state: 'Kerala', type: 'launch_station' },
    { name: 'Hasan', state: 'Karnataka', type: 'master_control' },
    { name: 'Byalalu', state: 'Karnataka', type: 'deep_space' }
  ],

  ports: [
    { name: 'Jawaharlal Nehru Port', state: 'Maharashtra', type: 'major' },
    { name: 'Port of Mumbai', state: 'Maharashtra', type: 'major' },
    { name: 'Chennai Port', state: 'Tamil Nadu', type: 'major' },
    { name: 'Visakhapatnam Port', state: 'Andhra Pradesh', type: 'major' },
    { name: 'Kolkata Port', state: 'West Bengal', type: 'major' },
    { name: 'Paradip Port', state: 'Odisha', type: 'major' },
    { name: 'Kochi Port', state: 'Kerala', type: 'major' },
    { name: 'New Mangalore', state: 'Karnataka', type: 'major' }
  ],

  refineries: [
    { name: 'Jamnagar', state: 'Gujarat', owner: 'Reliance', capacity: '1.24M bpd' },
    { name: 'Paradip', state: 'Odisha', owner: 'IOCL', capacity: '300K bpd' }
  ],

  dataCenters: [
    { name: 'Mumbai DC', operator: 'AWS', region: 'ap-south-1' },
    { name: 'Hyderabad DC', operator: 'Microsoft', region: 'centralindia' },
    { name: 'Chennai DC', operator: 'Google', region: 'asia-south1' },
    { name: 'Delhi NCR DC', operator: 'AWS', region: 'ap-south-2' }
  ],

  smartCities: [
    // 100 smart cities list with progress metrics
  ]
};
```

---

## Compliance Requirements

### DPDP Act 2023 (Digital Personal Data Protection Act)

**Key Requirements:**

| Requirement | Implementation | Status |
|-------------|----------------|--------|
| Consent Management | Explicit consent before collecting personal data | Required |
| Data Minimization | Collect only necessary data | Required |
| Purpose Limitation | Use data only for stated purposes | Required |
| Data Localization | Store personal data in India | Required |
| Right to Access | Users can request their data | Required |
| Right to Correction | Users can correct their data | Required |
| Right to Erasure | Users can delete their data | Required |
| Data Breach Notification | Report breaches within 72 hours | Required |

**Implementation:**
```typescript
// src/utils/compliance/dpdp.ts
export const dpdpCompliance = {
  // Data residency
  storage: {
    primary: 'IN-MUM',    // Mumbai AWS region
    backup: 'IN-DEL',     // Delhi region
    crossBorder: false    // No PII outside India
  },

  // Consent management
  consent: {
    required: true,
    granular: true,       // Per-purpose consent
    withdrawable: true,   // Can withdraw anytime
    verifiable: true      // Proof of consent
  },

  // User rights
  userRights: {
    access: '/api/user/data-access',
    correction: '/api/user/data-correction',
    erasure: '/api/user/data-erasure',
    portability: '/api/user/data-portability'
  },

  // Data breach handling
  breachProtocol: {
    notificationHours: 72,
    certInEmail: 'incident@cert-in.org.in',
    boardNotification: true
  }
};
```

### CERT-In Guidelines

**Security Requirements:**
- Encryption: AES-256 for data at rest
- TLS 1.3 for data in transit
- Key storage: India-only HSM
- Incident reporting to CERT-In within 6 hours
- Quarterly security audits

```typescript
// src/utils/compliance/cert-in.ts
export const certInCompliance = {
  encryption: {
    atRest: 'AES-256-GCM',
    inTransit: 'TLS-1.3',
    keyManagement: 'AWS KMS India (Mumbai)'
  },

  incidentReporting: {
    enabled: true,
    certInEndpoint: 'https://cert-in.org.in/incident-reporting',
    requiredWithin: 6, // hours
    categories: [
      'unauthorized_access',
      'data_breach',
      'malware',
      'dos_attack',
      'ransomware'
    ]
  },

  audit: {
    frequency: 'quarterly',
    scope: ['infrastructure', 'application', 'data'],
    retention: '7 years'
  }
};
```

### GST Compliance

```typescript
// src/utils/compliance/gst.ts
export const gstCompliance = {
  enabled: true,
  hsnCode: '998431',     // Software services
  cgstRate: 0.09,        // 9%
  sgstRate: 0.09,        // 9%
  igstRate: 0.18,        // 18% (inter-state)

  invoice: {
    prefix: 'INV-IN-',
    format: 'GST-compliant',
    digitalSignature: true,
    qrCode: true
  },

  filing: {
    frequency: 'monthly',
    gstr1: true,         // Outward supplies
    gstr3b: true         // Summary return
  }
};
```

### RBI Guidelines (for Payments)

- Payment data must be stored in India
- End-to-end encryption for payment instructions
- 2FA for all transactions
- Real-time transaction monitoring

---

## Technical Implementation

### Architecture for India

```
┌─────────────────────────────────────────────────────────────────┐
│                      CLIENT LAYER                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Web App    │  │  Desktop App │  │     PWA      │          │
│  │  (Vite)      │  │   (Tauri)    │  │(Workbox)     │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                 │                  │                  │
│         └─────────────────┴──────────────────┘                  │
│                     │                                            │
│         ┌───────────┴────────────┐                              │
│         │  India-Specific UI     │                              │
│         │  • Hindi/Devanagari    │                              │
│         │  • Indian date format  │                              │
│         │  • Lakh/Crore numbers  │                              │
│         └───────────┬────────────┘                              │
└─────────────────────┼──────────────────────────────────────────┘
                      │
┌─────────────────────┼──────────────────────────────────────────┐
│                     ▼                                            │
│              Vercel Edge (Mumbai Region)                         │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │  API Functions (60+)                                    │    │
│  │  ┌──────────────┬──────────────┬─────────────────────┐  │    │
│  │  │ Indian APIs  │ Global APIs  │ AI/ML Pipeline      │  │    │
│  │  ├──────────────┼──────────────┼─────────────────────┤  │    │
│  │  │ • NSE/BSE    │ • GDELT      │ • Groq (Llama)      │  │    │
│  │  │ • RBI        │ • ACLED      │ • Classification    │  │    │
│  │  │ • IMD        │ • USGS       │ • Summarization     │  │    │
│  │  │ • ECI        │ • NASA       │                     │  │    │
│  │  └──────────────┴──────────────┴─────────────────────┘  │    │
│  └─────────────────────────────────────────────────────────┘    │
│                      │                                           │
│  ┌───────────────────┴───────────────────────────────────┐      │
│  │  Redis Cache (Upstash - Mumbai)                        │      │
│  │  • Indian market data (60s TTL)                        │      │
│  │  • News classification (24h TTL)                       │      │
│  │  • User sessions                                       │      │
│  └─────────────────────────────────────────────────────────┘      │
└──────────────────────────────────────────────────────────────────┘
```

### Performance Optimizations for India

```typescript
// src/utils/india-optimizations.ts
export const indiaOptimizations = {
  // Network-aware loading
  networkAdaptive: {
    async detectQuality() {
      const connection = (navigator as any).connection;
      if (!connection) return 'high';

      const effectiveType = connection.effectiveType; // '2g', '3g', '4g'

      return {
        quality: effectiveType === '4g' ? 'high' : 'low',
        maxZoom: effectiveType === '2g' ? 6 : (effectiveType === '3g' ? 10 : 16),
        disable3D: effectiveType === '2g',
        imageQuality: effectiveType === '2g' ? 0.3 : 0.8,
        batchRequests: effectiveType !== '4g'
      };
    }
  },

  // Aggressive caching for offline
  offlineSupport: {
    precacheIndiaData: [
      '/data/india/states.geojson',
      '/data/india/districts.geojson',
      '/data/india/critical-infrastructure.json',
      '/locales/hi.json',
      '/locales/ta.json'
    ],
    cacheStrategy: 'CacheFirst',
    maxAge: '30d'
  },

  // Low-memory mode
  lowMemoryMode: {
    enabled: navigator.deviceMemory < 4, // < 4GB RAM
    maxLayers: 3,           // Down from 8
    disableAnimations: true,
    virtualScrollBuffer: 5, // Down from 20
    textureQuality: 'low'
  },

  // Data saver mode
  dataSaver: {
    enabled: false, // User toggle
    compressImages: true,
    disableLiveStreams: true,
    textOnlyNews: true,
    skipPreflight: true // Reduce OPTIONS requests
  }
};
```

---

## Monetization Strategy

### Tier Structure

| Tier | Price (INR) | Target | Features |
|------|-------------|--------|----------|
| **Free** | ₹0 | General public | Delayed news (30min), basic layers, 5 states |
| **Pro** | ₹499/month | Professionals | Real-time, all layers, all states, border alerts |
| **Enterprise** | ₹4,999/month | Corporates | API access, custom dashboards, exports |
| **Government** | Custom | Govt agencies | Air-gapped, classified feeds, 24/7 support |

### Payment Integration

**Primary: Razorpay**
- Supports UPI, Cards, NetBanking, Wallets
- GST invoicing built-in
- Subscription management
- Webhook support

**Secondary: UPI Deep Linking**
```typescript
// Direct UPI payment
const upiUrl = `upi://pay?pa=indiamonitor@upi` +
               `&pn=IndiaMonitor` +
               `&am=${amount}` +
               `&tn=Subscription:${plan}` +
               `&cu=INR`;

window.location.href = upiUrl;
```

---

## Competitive Analysis

### Existing Solutions in India

| Platform | Type | Limitations | IndiaMonitor Advantage |
|----------|------|-------------|----------------------|
| **SATP** | Security research | Static, no real-time | Real-time, visualization |
| **IDSA** | Defense think tank | Academic, slow | Operational intelligence |
| **Google Crisis Map** | Disaster tracking | Limited sources | India-specific sources |
| **NSE/BSE Apps** | Finance | No geopolitical | Unified intelligence |
| **Election Commission** | Elections | Only election time | Continuous monitoring |
| **IMD Website** | Weather | Poor UX | Integrated dashboard |

### Differentiation

1. **Unified Platform**: Only platform combining security, economy, infrastructure
2. **Real-time**: Live data vs. static reports
3. **Geographic Intelligence**: 3D visualization of borders
4. **State-level**: Beyond national-level data
5. **Border Monitoring**: LAC/LoC specific tracking
6. **Mobile-first**: Designed for Indian conditions

---

## Implementation Roadmap

### Phase 1: Foundation (Weeks 1-4)
- [ ] Deploy India-specific infrastructure (Vercel Mumbai)
- [ ] Set up Redis cache in India region
- [ ] Create India variant configuration
- [ ] Add Hindi locale
- [ ] Implement Indian number/date formatting

### Phase 2: Core Features (Weeks 5-8)
- [ ] Build StateBriefPanel
- [ ] Build BorderSecurityPanel
- [ ] Add Indian news sources (50+ feeds)
- [ ] Create India GeoJSON data files
- [ ] Integrate NSE/BSE APIs

### Phase 3: Advanced Features (Weeks 9-12)
- [ ] Build ElectionMonitorPanel
- [ ] Build DisasterAlertPanel
- [ ] Build StartupEcosystemPanel
- [ ] Integrate IMD, NCS, NDMA APIs
- [ ] Add border monitoring alerts

### Phase 4: Compliance (Weeks 13-14)
- [ ] Implement DPDP compliance
- [ ] Data residency controls
- [ ] GST integration
- [ ] CERT-In security reporting

### Phase 5: Optimization (Weeks 15-16)
- [ ] Network-adaptive rendering
- [ ] Low-memory mode
- [ ] Data saver features
- [ ] Performance testing on Jio networks

---

**Next:** See [File-by-File Modification Guide](../modification-guide/README.md) for implementation details.
