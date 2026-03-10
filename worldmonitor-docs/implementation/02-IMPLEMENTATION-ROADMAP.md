# India Monitor - Practical Implementation Roadmap

## Executive Summary

This document provides a step-by-step implementation guide for deploying India Monitor, including all API keys required, infrastructure setup, costs, and resource requirements.

---

## 📋 API Keys & Credentials Required

### Essential APIs (Free Tier Available)

| Service | API Key Required | Free Tier | Paid Tier Cost |
|---------|-----------------|-----------|----------------|
| **Vercel** | Yes (Account) | Free (6TB bandwidth) | $20/mo (Pro) |
| **Upstash Redis** | Yes | Free (10k req/day) | $10/mo (Pay-as-you-go) |
| **Groq** | Yes | $500 free credits | $0.50-1.50 per 1M tokens |
| **MapTiler** | Yes | Free (100k loads/mo) | $29/mo |
| **Sentry** | Yes (DSN) | Free (5k errors) | $26/mo |

### India-Specific APIs (Mixed)

| Service | API Key | Cost | Status |
|---------|---------|------|--------|
| **NSE India** | No | Free | Public scraping |
| **RBI Data** | No | Free | Public data |
| **IMD Weather** | Required | Free for govt | Apply needed |
| **ECI Elections** | No | Free | Public data |
| **NCS Earthquakes** | No | Free | Public API |
| **NDMA Feeds** | No | Free | RSS feeds |
| **SATP** | No | Free | Web scraping |
| **Yahoo Finance** | No | Free | Rate limited |
| **CoinGecko** | Optional | Free/Paid | $129/mo Pro |

### Optional/Paid APIs

| Service | Purpose | Cost |
|---------|---------|------|
| **Kite Connect** (Zerodha) | Advanced NSE data | ₹2000/mo |
| **Razorpay** | Payments | 2% per transaction |
| **OpenRouter** | AI fallback | $0.60 per 1M tokens |
| **NewsAPI** | News aggregation | $449/mo |

---

## 🚀 Phase-by-Phase Implementation

### Phase 0: Foundation Setup (Week 1)

#### Day 1-2: Account Setup

```bash
# 1. GitHub Account (if not exists)
# 2. Fork worldmonitor repository

# 3. Vercel Setup
npm i -g vercel
vercel login

# 4. Create project
vercel project add india-monitor

# 5. Upstash Redis
# Go to upstash.com → Create Redis DB in Mumbai region

# 6. Groq Account
# Go to console.groq.com → Create API key
```

**Environment Variables Template:**
```bash
# .env.local

# Core
VITE_VARIANT=india
NODE_ENV=production

# Vercel
VERCEL_TOKEN=your_token_here

# Upstash Redis (Mumbai region)
UPSTASH_REDIS_REST_URL=https://your-db.upstash.io
UPSTASH_REDIS_REST_TOKEN=your_token_here

# AI/ML
GROQ_API_KEY=grok-your-key-here
OPENROUTER_API_KEY=sk-or-v1-your-key-here

# Maps
VITE_MAPTILER_KEY=your-maptiler-key

# Monitoring
VITE_SENTRY_DSN=https://your-dsn@sentry.io/project-id

# India-specific (no keys needed for these)
# NSE, RBI data are public
```

**Estimated Cost Phase 0: $0** (using free tiers)

---

#### Day 3-5: Local Development Setup

```bash
# Clone repository
git clone https://github.com/koala73/worldmonitor.git india-monitor
cd india-monitor

# Install dependencies
npm install

# Copy environment template
cp .env.example .env.local

# Edit .env.local with your keys
# (use nano/vim or your editor)

# Create India variant config
mkdir -p src/config/variants
touch src/config/variants/india.ts

# Start development server
npm run dev:india
```

**Expected Result:**
- Development server running on `http://localhost:3000`
- Default view: India centered on map

---

#### Day 6-7: Basic Configuration

**Files to Create:**

1. `src/config/variants/india.ts` (see template in modification guide)
2. Add Indian feeds to `src/config/feeds.ts`
3. Create first locale file `src/locales/hi.json`

**Test:**
```bash
# Verify variant loads
VITE_VARIANT=india npm run dev

# Check console for errors
# Should show: "Loading India Monitor variant"
```

---

### Phase 1: Core Features (Weeks 2-3)

#### Week 2: State Data & APIs

**Day 8-9: State Data API**

Create `api/india/state-data.js`:
- Hardcode 28 states + 8 UTs data
- Add demographics from Census 2011/2021
- Add GDP data from RBI

**Test:**
```bash
curl "http://localhost:3000/api/india/state?code=MH"
# Should return Maharashtra data
```

**Day 10-11: NSE API**

Create `api/india/nse-data.js`:
- Scrape NSE India website
- Handle rate limiting
- Cache for 60 seconds

**Day 12-14: StateBriefPanel**

Create component:
- Display CM/Governor info
- Show GDP, population
- Integrate with API

**Expected Result:** Clicking Maharashtra on map shows state details

---

#### Week 3: Border Security & News

**Day 15-16: Border Alerts API**

Create `api/india/border-alerts.js`:
- Aggregate from SATP, IDRW
- Classify by border type (LAC/LoC/IB)
- Severity levels

**Day 17-18: BorderSecurityPanel**

Create component:
- Tabbed interface (LAC/LoC/IB)
- Alert cards with severity
- Map integration

**Day 19-21: Indian News Feeds**

Add to `src/config/feeds.ts`:
- Times of India
- The Hindu
- Indian Express
- Economic Times
- IDRW

**Test:** News panel shows Indian sources

---

### Phase 2: Advanced Features (Weeks 4-5)

#### Week 4: Elections & Disasters

**Day 22-24: Election Data**

Create `api/india/election-results.js`:
- Mock data for now
- Structure for real-time results
- Constituency-level

**Day 25-26: ElectionMonitorPanel**

- Map of constituencies
- Results display
- Historical comparison

**Day 27-28: Disaster Alerts**

Create `api/india/disaster-alerts.js`:
- IMD RSS feeds
- NDMA alerts
- Earthquake data (NCS)

---

#### Week 5: UI Polish & Optimization

**Day 29-30: Localization**

- Complete Hindi translations
- Add Tamil, Telugu, Bengali
- Date/number formatting

**Day 31-33: Mobile Optimization**

- Network detection
- Low-memory mode
- Data saver features

**Day 34-35: Testing**

- E2E tests with Playwright
- Mobile testing
- Performance profiling

---

### Phase 3: Compliance & Deployment (Week 6)

#### Day 36-38: Compliance

1. **Data Residency:**
   - Deploy to Vercel Mumbai region
   - Move Redis to Mumbai
   - Verify no PII leaves India

2. **DPDP Compliance:**
   - Add consent banner
   - Create privacy policy
   - Implement data export/deletion

3. **Security:**
   - CERT-In reporting setup
   - Incident response plan
   - Security headers

---

#### Day 39-40: Production Deployment

```bash
# Deploy to production
vercel --prod

# Set environment variables in Vercel dashboard
vercel env add GROQ_API_KEY production
vercel env add UPSTASH_REDIS_REST_URL production

# Verify deployment
vercel --version
```

**Production Checklist:**
- [ ] Domain configured (indiamonitor.in)
- [ ] SSL certificate active
- [ ] API keys set
- [ ] Redis connected
- [ ] Monitoring active
- [ ] Backup configured

---

### Phase 4: Launch (Week 7)

#### Day 41-42: Soft Launch

- Invite beta users
- Monitor error rates
- Collect feedback
- Fix critical bugs

#### Day 43-45: Public Launch

- Announce on social media
- Submit to Google News
- SEO optimization
- Press releases

#### Day 46-49: Post-Launch

- Monitor performance
- User support
- Iterate based on feedback

---

## 💰 Total Cost Breakdown

### Development Phase (One-time)

| Item | Cost |
|------|------|
| Domain (indiamonitor.in) | ₹800/year |
| GitHub Pro (optional) | $4/mo |
| **Total** | **~₹1,000** |

### Monthly Operating Costs

| Service | Free Tier | Recommended | Enterprise |
|---------|-----------|-------------|------------|
| Vercel | Free | $20 | Pro plan |
| Upstash | Free | $10 | $50 |
| Groq | $500 credits | ~$50 | $200+ |
| MapTiler | Free | $29 | $100 |
| Sentry | Free | $26 | $80 |
| **Total** | **$0** | **~$135/mo** | **~$500/mo** |

### With Paid APIs (Advanced)

| Service | Cost |
|---------|------|
| Kite Connect | ₹2,000/mo |
| Razorpay | 2% transaction fee |
| NewsAPI | $449/mo |
| **Total** | **~₹60,000/mo** |

---

## 👥 Team Requirements

### Minimum Viable Team (4 people)

| Role | Responsibility | Duration |
|------|--------------|----------|
| **Frontend Dev** | UI components, maps | Full-time |
| **Backend Dev** | APIs, data integration | Full-time |
| **DevOps** | Infrastructure, deployment | Part-time |
| **QA/Tester** | Testing, bug reports | Part-time |

### Ideal Team (6 people)

Add:
- **UX Designer** - Mobile-first design
- **Content Manager** - News curation, translations

---

## 🔧 Tools & Software

### Development
- VS Code (free)
- GitHub Desktop (free)
- Postman (free)
- Chrome DevTools (free)

### Design
- Figma (free tier)
- Canva (for graphics)

### Monitoring
- Vercel Analytics (free)
- Sentry (free tier)
- UptimeRobot (free)

### Communication
- Slack (free)
- Discord (free)
- Notion (free tier)

---

## ⚠️ Risk Mitigation

### Technical Risks

| Risk | Mitigation |
|------|------------|
| **NSE blocks scraping** | Use Kite Connect API (paid) |
| **Groq rate limits** | Implement OpenRouter fallback |
| **Redis exceeds limits** | Upgrade plan or implement local cache |
| **Map tiles expensive** | Use open tile servers as backup |

### Legal Risks

| Risk | Mitigation |
|------|------------|
| **DPDP violation** | Consult legal counsel, implement consent |
| **Data residency breach** | Audit all data flows |
| **Copyright issues** | Fair use for news, proper attribution |

---

## 📊 Success Metrics

### Week 1 (Launch)
- [ ] Site loads < 3 seconds
- [ ] 0 critical bugs
- [ ] Mobile responsive

### Month 1
- [ ] 1,000 visitors
- [ ] < 1% error rate
- [ ] 4+ star rating

### Month 3
- [ ] 10,000 visitors
- [ ] 1,000 registered users
- [ ] ₹50,000 revenue (if monetized)

---

## 🆘 Emergency Contacts

| Service | Contact | Issue |
|---------|---------|-------|
| Vercel Support | support@vercel.com | Deployment issues |
| Upstash Support | support@upstash.com | Redis issues |
| Groq Support | support@groq.com | AI API issues |
| CERT-In | incident@cert-in.org.in | Security incidents |

---

**Ready to start?** Begin with Phase 0: Foundation Setup
