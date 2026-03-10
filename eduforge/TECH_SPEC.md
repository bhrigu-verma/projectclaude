# EduForge AI - Technical Specification

## 1. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client (React/Next.js)                   │
│                    (Web App + Mobile Responsive)                 │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTPS/WSS
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                     API Server (FastAPI)                        │
│              (Authentication, Routes, Business Logic)           │
└────────────────────────────┬────────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
     ┌────────────┐  ┌────────────┐  ┌────────────┐
     │ Document   │  │   Vector    │  │   Model    │
     │ Processor  │  │  Database   │  │  Inference │
     │  (Python)  │  │ (Qdrant)    │  │  (vLLM)    │
     └────────────┘  └────────────┘  └────────────┘
              │              │              │
              └──────────────┼──────────────┘
                             ▼
                   ┌─────────────────┐
                   │  Your Course    │
                   │    Materials    │
                   └─────────────────┘
```

## 2. Tech Stack

### Frontend
- **Framework**: Next.js 14 (App Router)
- **UI Library**: shadcn/ui + Aceternity UI
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Forms**: React Hook Form + Zod
- **Icons**: Lucide React

### Backend
- **API Server**: FastAPI (Python)
- **Database**: PostgreSQL (via Supabase or self-hosted)
- **Vector Database**: Qdrant (for semantic search)
- **Authentication**: Supabase Auth or JWT

### AI Infrastructure
- **Model Serving**: vLLM (on your H100)
- **Embedding Model**: BAAI/bge-small-en-v1.5
- **LLM Options**:
  - Primary: Qwen2.5-72B-Instruct
  - Fallback: Mixtral 8x22B
- **Document Processing**: PyMuPDF, python-docx, pdfplumber

### Deployment
- **Container**: Docker + Docker Compose
- **Reverse Proxy**: Traefik (SSL termination)
- **Infrastructure**: Your H100 server (can be deployed to cloud VM later)

## 3. Key Components

### Document Ingestion Pipeline
```
Upload → Extract Text → Chunk → Embed → Store in Qdrant
```

### Chat Pipeline
```
User Query → Embed → Search Qdrant → Build Context → LLM → Response
```

### Key Files Structure
```
eduforge/
├── frontend/                 # Next.js app
│   ├── app/
│   │   ├── page.tsx        # Landing page
│   │   ├── dashboard/      # Main app
│   │   ├── knowledge/     # Knowledge base management
│   │   └── chat/          # Chat interface
│   ├── components/        # UI components
│   └── lib/               # Utilities
├── backend/
│   ├── api/
│   │   ├── routes/        # API endpoints
│   │   └── models/        # Pydantic models
│   ├── services/
│   │   ├── document.py   # Document processing
│   │   ├── embedding.py  # Embedding generation
│   │   └── chat.py       # Chat logic
│   ├── core/
│   │   ├── config.py     # Configuration
│   │   └── security.py   # Auth utilities
│   └── main.py           # FastAPI app
└── inference/            # vLLM serving
```

## 4. API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login
- `POST /api/auth/logout` - Logout

### Knowledge Base
- `POST /api/knowledge/upload` - Upload document
- `GET /api/knowledge/list` - List uploaded docs
- `DELETE /api/knowledge/{id}` - Delete document

### Chat
- `POST /api/chat/message` - Send message (streaming)
- `GET /api/chat/history/{session_id}` - Get chat history

### Admin
- `GET /api/admin/stats` - Usage statistics

## 5. Data Models

### User
- id, email, password_hash, name, role, created_at

### KnowledgeBase
- id, user_id, name, description, created_at

### Document
- id, knowledge_base_id, filename, file_type, chunks_count, processed_at

### ChatSession
- id, user_id, knowledge_base_id, title, created_at

### ChatMessage
- id, session_id, role (user/assistant), content, created_at

## 6. Deployment

### Single Server Setup (Your H100)
```yaml
# docker-compose.yml
services:
  frontend:
    build: ./frontend
    ports: [3000:3000]

  backend:
    build: ./backend
    ports: [8000:8000]
    environment:
      - DATABASE_URL=postgresql://...
      - QDRANT_HOST=qdrant
      - VLLM_HOST=inference

  qdrant:
    image: qdrant/qdrant
    ports: [6333:6333]

  inference:
    image: vllm/vllm-openai
    ports: [8001:8001]
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
```

## 7. Performance Targets

- **First Response**: < 2 seconds (with preloaded model)
- **Document Processing**: < 10 seconds for 50-page PDF
- **Concurrent Users**: Support 20-50 simultaneous chats
- **Model Memory**: ~40GB for 72B model on H100 (quantized)

## 8. Security

- All endpoints require authentication (except register/login)
- Passwords hashed with bcrypt
- JWT tokens with 24h expiry
- CORS configured for frontend origin only
- Rate limiting on API endpoints
- File upload validation (type and size limits)

## 9. Pricing Strategy (Self-Hosted License)

| Tier | Users | Price | Features |
|------|-------|-------|----------|
| Starter | 50 | $2,500/yr | Basic chat, 1 knowledge base |
| Pro | 200 | $7,500/yr | Unlimited KBs, grading, analytics |
| Enterprise | Unlimited | $15,000/yr | Custom models, SSO, priority support |

## 10. Success Metrics

- **Week 1**: Working demo, landing page live
- **Week 2-3**: 5 bootcamps showing interest
- **Week 4**: First paying customer
- **Month 2**: 3 customers, 2 more in pipeline
- **Month 3**: 5+ customers, product refined
