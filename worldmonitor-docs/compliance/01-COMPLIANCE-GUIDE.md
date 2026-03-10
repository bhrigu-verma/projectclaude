# India Monitor - Compliance & Regulatory Guide

## Overview

This document outlines all compliance requirements for deploying India Monitor in the Indian market, including data protection, financial regulations, security standards, and operational requirements.

---

## Data Protection Compliance

### Digital Personal Data Protection Act (DPDP) 2023

#### Key Requirements

| Requirement | Implementation | Verification |
|-------------|----------------|------------|
| **Consent** | Explicit opt-in for data collection | Cookie banner + settings |
| **Purpose Limitation** | Data used only for stated purposes | Privacy policy documentation |
| **Data Minimization** | Collect only necessary data | Audit data collection points |
| **Storage Limitation** | Delete data after purpose fulfilled | Automated cleanup jobs |
| **Security Safeguards** | AES-256 encryption, access controls | Security audit |
| **Data Localization** | Store personal data in India only | AWS Mumbai/Delhi regions |

#### Implementation

```typescript
// src/utils/compliance/dpdp.ts
export const dpdpConfig = {
  consent: {
    required: true,
    types: ['essential', 'analytics', 'personalization'],
    granular: true,
    withdrawable: true
  },

  storage: {
    regions: ['ap-south-1', 'ap-south-2'], // Mumbai, Hyderabad
    crossBorderTransfer: false,
    encryption: 'AES-256-GCM'
  },

  retention: {
    userData: '2 years',
    analytics: '1 year',
    logs: '90 days'
  },

  rights: {
    access: '/api/user/data-access',
    correction: '/api/user/data-correction',
    erasure: '/api/user/data-erasure',
    portability: '/api/user/data-portability'
  }
};
```

#### Consent Flow

```
User visits site
    │
    ▼
Show consent banner
    │
    ├─▶ User accepts all ──▶ Store consent ──▶ Enable all features
    │
    ├─▶ User customizes ──▶ Store granular consent ──▶ Enable selected
    │
    └─▶ User rejects ──▶ Store rejection ──▶ Essential only
```

---

## CERT-In Compliance

### Indian Computer Emergency Response Team Guidelines

#### Security Requirements

| Category | Requirement | Implementation |
|----------|-------------|----------------|
| **Encryption** | AES-256 for data at rest | AWS KMS with India keys |
| **Transport** | TLS 1.3 minimum | Cloudflare/CloudFront |
| **Authentication** | MFA for admin access | AWS IAM + TOTP |
| **Access Control** | RBAC with least privilege | IAM policies |
| **Logging** | Audit all access | CloudTrail + custom logs |
| **Monitoring** | Real-time threat detection | AWS GuardDuty |

#### Incident Reporting

```typescript
// src/utils/compliance/cert-in.ts
export const certInConfig = {
  reporting: {
    enabled: true,
    email: 'incident@cert-in.org.in',
    timeline: {
      detection: 0,
      initialReport: 6,     // hours
      detailedReport: 24,   // hours
      closure: 72           // hours
    }
  },

  contact: {
    hotline: '+91-1800-11-4949',
    website: 'https://cert-in.org.in'
  },

  incidentTypes: [
    'unauthorized_access',
    'data_breach',
    'malware_infection',
    'ddos_attack',
    'ransomware',
    'phishing'
  ]
};
```

#### Incident Response Protocol

```
Incident Detected
    │
    ▼
Classify Severity
    │
    ├─▶ Critical ──▶ Immediate email to CERT-In ──▶ CEO notification
    ├─▶ High ─────▶ Report within 6 hours ──▶ CISO notification
    └─▶ Medium ───▶ Log for quarterly report
    │
    ▼
Document Timeline
    │
    ▼
Submit Detailed Report (24h)
    │
    ▼
Remediation & Follow-up
    │
    ▼
Close Incident (72h)
```

---

## Financial Compliance

### GST (Goods and Services Tax)

#### Registration Requirements

| Aspect | Requirement |
|--------|-------------|
| **Registration** | Mandatory if turnover > ₹20L |
| **HSN Code** | 998431 (Software services) |
| **CGST Rate** | 9% |
| **SGST Rate** | 9% (intra-state) |
| **IGST Rate** | 18% (inter-state) |

#### Invoice Format

```typescript
// src/utils/compliance/gst.ts
export interface GSTInvoice {
  invoiceNumber: string;      // Format: INV-IN-YYYY-XXXXX
  invoiceDate: string;        // ISO 8601
  supplyType: 'B2B' | 'B2C';
  reverseCharge: boolean;

  supplier: {
    name: string;
    gstin: string;            // 15-character GST number
    address: string;
    state: string;
    stateCode: string;        // 2-digit code
  };

  customer: {
    name: string;
    gstin?: string;           // Optional for B2C
    address: string;
    state: string;
    stateCode: string;
  };

  items: Array<{
    description: string;
    hsnCode: string;          // 998431
    quantity: number;
    unit: string;
    unitPrice: number;
    discount?: number;
    taxableValue: number;
    cgst: { rate: number; amount: number };
    sgst: { rate: number; amount: number };
    igst?: { rate: number; amount: number };
  }>;

  totals: {
    taxableValue: number;
    cgst: number;
    sgst: number;
    igst?: number;
    totalAmount: number;
  };

  payment: {
    mode: 'upi' | 'card' | 'netbanking';
    status: 'paid' | 'pending';
    paidAt?: string;
  };
}
```

#### Filing Schedule

| Return | Frequency | Due Date |
|--------|-----------|----------|
| GSTR-1 | Monthly | 11th of next month |
| GSTR-3B | Monthly | 20th of next month |
| GSTR-9 | Annual | 31st December |

### RBI Payment Guidelines

#### Data Localization

```typescript
// Payment data MUST be stored in India only
export const rbiPaymentConfig = {
  storage: {
    primary: 'ap-south-1',     // Mumbai
    backup: 'ap-south-2',      // Hyderabad
    crossBorder: false
  },

  dataTypes: [
    'payment_instructions',
    'transaction_data',
    'customer_credentials',
    'settlement_data'
  ],

  retention: '5 years'
};
```

#### Security Requirements

- **End-to-end encryption** for all payment instructions
- **2FA** mandatory for all transactions
- **Tokenization** for card data storage
- **Real-time monitoring** for fraud detection

---

## Operational Compliance

### MeitY (Ministry of Electronics and IT)

#### App/Website Requirements

| Requirement | Status | Implementation |
|-------------|--------|----------------|
| **Terms of Service** | Required | Legal document |
| **Privacy Policy** | Required | DPDP-compliant |
| **Grievance Officer** | Required | Contact details |
| **Data Protection Officer** | Required if significant | Appointment |

#### Grievance Handling

```
User Complaint
    │
    ▼
Auto-acknowledge (24h)
    │
    ▼
Categorize & Assign
    │
    ▼
Resolve (30 days max)
    │
    ├─▶ Resolved ──▶ Close ──▶ Feedback
    │
    └─▶ Not resolved ──▶ Escalate ──▶ Appeal process
```

---

## Data Residency Matrix

| Data Type | Storage Location | Backup | Cross-border |
|-----------|-----------------|--------|--------------|
| **User PII** | AWS Mumbai | AWS Hyderabad | ❌ Never |
| **Payment Data** | AWS Mumbai | AWS Hyderabad | ❌ Never |
| **Logs** | AWS Mumbai | AWS Hyderabad | ❌ Never |
| **News Content** | Global CDN | - | ✅ Public data |
| **Map Tiles** | Global CDN | - | ✅ Public data |
| **Aggregated Analytics** | AWS Mumbai | - | ✅ Anonymized only |

---

## Compliance Checklist

### Pre-Launch

- [ ] DPDP compliance audit
- [ ] Data localization verification
- [ ] Encryption implementation review
- [ ] Access control testing
- [ ] Incident response plan documented
- [ ] CERT-In contact established
- [ ] GST registration completed
- [ ] Privacy policy published
- [ ] Terms of service published
- [ ] Grievance officer appointed

### Ongoing

- [ ] Quarterly security audits
- [ ] Monthly access reviews
- [ ] GST filings on schedule
- [ ] Incident reports to CERT-In (if any)
- [ ] Annual DPDP compliance review
- [ ] Data retention policy enforcement

---

## Compliance Contacts

| Authority | Contact | Purpose |
|-----------|---------|---------|
| **CERT-In** | incident@cert-in.org.in | Security incidents |
| **MeitY** | dpdp-compliance@meity.gov.in | DPDP queries |
| **GST Helpdesk** | helpdesk@gst.gov.in | GST technical issues |
| **RBI** | dpdp@rbi.org.in | Payment data queries |

---

## Audit Trail

All compliance activities must be logged:

```typescript
interface ComplianceLog {
  timestamp: string;
  action: string;
  user: string;
  dataSubject?: string;
  dataTypes?: string[];
  legalBasis?: string;
  result: 'success' | 'failure';
  notes?: string;
}
```

---

**Document Version:** 1.0
**Last Updated:** February 19, 2026
**Next Review:** Quarterly
