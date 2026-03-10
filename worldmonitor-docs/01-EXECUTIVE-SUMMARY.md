# World Monitor - Executive Summary & Technical Overview

## Project Overview

**World Monitor** is an open-source, real-time global intelligence dashboard that aggregates AI-powered news feeds, geopolitical data, and infrastructure monitoring into a unified 3D globe interface. Built with TypeScript, Vite, deck.gl, and Tauri, it represents a cutting-edge approach to situational awareness and geopolitical intelligence.

**Repository:** https://github.com/koala73/worldmonitor
**License:** GNU Affero General Public License v3.0 (AGPL-3.0)
**Version:** 2.4.1

---

## Core Capabilities

### Data Intelligence
- **150+ RSS Feeds** across geopolitics, technology, and finance domains
- **35+ Data Layers** including conflicts, military bases, nuclear facilities, undersea cables
- **8 Live Video Streams** from major news networks
- **19 Live Webcams** from geopolitical hotspots
- **AI-Powered Analysis** using Groq (Llama 3.1 8B) and OpenRouter

### Geographic Intelligence
- **Country Instability Index** scoring 22 tier-1 nations on 0-100 scale
- **Hybrid Threat Classification** combining keyword matching with LLM analysis
- **Focal Point Detection** correlating entities across news and military activity
- **Geographic Convergence Detection** via 1°×1° cell binning for multi-signal hotspots

### Platform Variants
1. **Full/World Monitor** - Geopolitics, military, conflicts, infrastructure
2. **Tech Monitor** - Startups, AI, cybersecurity, tech companies
3. **Finance Monitor** - Markets, central banks, Gulf FDI, macro signals
4. **India Monitor** (Proposed) - South Asian geopolitics, Indian economy, state-level monitoring

---

## Technology Stack

### Frontend
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Language | TypeScript | 5.7.2 | Type-safe development |
| Build Tool | Vite | 6.0.7 | Fast development & bundling |
| 3D Globe | deck.gl | 9.2.6 | WebGL-accelerated rendering |
| Maps | MapLibre GL JS | 5.16.0 | Vector tile maps |
| Localization | i18next | 25.8.10 | 13 languages + RTL support |
| ML (Browser) | Transformers.js | 2.17.2 | Client-side T5, NER, embeddings |
| Error Tracking | Sentry | 10.39.0 | Browser error monitoring |

### Desktop
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| Framework | Tauri | 2.10.0 | Rust-based desktop shell |
| Sidecar | Node.js | LTS | Local API server (port 46123) |
| Security | keyring crate | - | OS keychain integration |

### Backend/Edge
| Component | Technology | Purpose |
|-----------|-----------|---------|
| Functions | Vercel Edge Functions | 60+ API endpoints |
| Caching | Upstash Redis | Distributed caching |
| Real-time | Railway WebSocket | AIS, OpenSky streaming |
| AI | Groq API | Llama 3.1 8B inference |
| AI Fallback | OpenRouter | Redundancy |

### Data Sources
| Category | Sources |
|----------|---------|
| News/Events | GDELT, ACLED, 150+ RSS feeds |
| Transportation | OpenSky, AIS, MarineTraffic |
| Environment | USGS Earthquakes, NASA FIRMS, NOAA |
| Financial | Yahoo Finance, CoinGecko, FRED |
| Social | HackerNews, Reddit, YouTube Live |

---

## Architecture Highlights

### Three-Tier Caching Strategy
```
Request → [1] In-Memory (60s-900s) → [2] Redis (120s-900s) → [3] Upstream API
```

### AI Deduplication
- Headlines hashed and checked against Redis before Groq calls
- 24-hour TTL for classification cache
- Circuit breakers for resilience

### Local-First Country Detection
- Client-side ray-casting on GeoJSON boundaries
- No network geocoding required
- Privacy-preserving

### Idle-Aware Resource Management
- Animations pause after 2 minutes of inactivity
- Reduces battery and CPU usage

---

## Indian Market Opportunity

### Why India Monitor?

1. **Geopolitical Significance**: Major regional power with complex borders (China, Pakistan, Nepal, Bangladesh, Myanmar, Sri Lanka)

2. **Economic Growth**: Fastest-growing major economy with unique market dynamics requiring specialized financial intelligence

3. **Infrastructure Scale**: Massive projects (PM Gati Shakti, Dedicated Freight Corridors) needing monitoring

4. **Security Concerns**: Border tensions, internal security, cyber threats, maritime security requiring real-time tracking

5. **Tech Ecosystem**: World's second-largest startup ecosystem needing specialized tracking

6. **Data Sovereignty**: DPDP Act 2023 requires India-hosted data for compliance

### Market Gap Analysis

| Existing Platform | Limitation | IndiaMonitor Advantage |
|------------------|------------|----------------------|
| SATP | Static, no real-time | Real-time aggregation |
| IDSA | Academic focus | Operational intelligence |
| Google Crisis Map | Generic, no India-specific | India-focused layers |
| NSE/BSE Apps | Finance only | Unified geopolitical + economic |
| News Apps | No visualization | 3D geographic intelligence |

### Key Differentiators
- First unified platform for security, economy, infrastructure, and geopolitics
- Real-time data from 150+ Indian and international sources
- 3D visualization of India's complex borders and infrastructure
- State-level granularity (28 states + 8 UTs)
- LAC/LoC real-time monitoring
- Constituency-level election tracking
- Mobile-first for Indian connectivity conditions

---

## Documentation Structure

This documentation package contains:

1. **Architecture Documentation** - System design, component interactions, data flows
2. **Code Structure Mapping** - File-by-file purpose and functionality
3. **Implementation Deep Dive** - Feature implementation details
4. **Indian Market Adaptation** - Complete adaptation strategy
5. **Technical Diagrams** - Visual architecture representations
6. **Modification Guide** - Step-by-step adaptation instructions
7. **Compliance Guide** - DPDP, GST, CERT-In requirements
8. **API Reference** - Complete API documentation

---

## Implementation Timeline

| Phase | Duration | Deliverables |
|-------|----------|--------------|
| Phase 1: Foundation | Weeks 1-4 | Infrastructure, localization, data layer |
| Phase 2: Indian Features | Weeks 5-8 | New APIs, components, map layers |
| Phase 3: Compliance | Weeks 9-12 | DPDP, GST, data residency |
| Phase 4: Optimization | Weeks 13-16 | Performance, testing, deployment |

**Total Duration:** 16 weeks
**Team Required:** 4-6 engineers (frontend, backend, DevOps, QA)

---

## Compliance Requirements

### Data Protection (DPDP Act 2023)
- Data residency in India (Mumbai/Delhi regions)
- Consent management for personal data
- Right to erasure implementation
- Data breach reporting within 6 hours to CERT-In

### Financial (GST)
- 18% GST on commercial subscriptions
- HSN Code 998431 for software services
- Invoice generation with GSTIN

### Security (CERT-In)
- AES-256 encryption
- India-only key storage (HSM)
- Incident reporting procedures
- 5-year data retention for financial records

---

## Next Steps

1. Review this documentation package thoroughly
2. Set up development environment as per [Setup Guide](./developer-setup.md)
3. Begin with Phase 1 implementation (Foundation)
4. Refer to [File-by-File Guide](./modification-guide/README.md) for specific changes
5. Follow [Compliance Checklist](./compliance/CHECKLIST.md) throughout development

---

**Document Version:** 1.0
**Last Updated:** February 19, 2026
**Author:** Technical Documentation Team
