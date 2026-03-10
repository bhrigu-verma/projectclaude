# EduForge - Self-Hosted AI Teaching Assistant

A self-hosted AI platform for education that lets schools deploy their own AI teaching assistant trained on their curriculum materials. Zero data leaves the school's infrastructure.

## Features

- **100% Private**: All data stays on your infrastructure
- **Train on Your Materials**: Upload PDFs, slides, syllabi, and notes
- **Socratic Mode**: Guide students to discover answers themselves
- **Document Processing**: Automatic text extraction and indexing
- **Knowledge Bases**: Organize content by course or subject

## Quick Start

### Prerequisites

- Docker and Docker Compose
- (Optional) NVIDIA GPU for local LLM inference

### Using Docker Compose

```bash
# Clone the repository
git clone https://github.com/yourusername/eduforge.git
cd eduforge

# Start all services
docker-compose up -d
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Manual Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/eduforge
VLLM_API_URL=http://localhost:8000/v1
LLM_MODEL=meta-llama/Meta-Llama-3.1-70B-Instruct
```

### GPU Setup (Optional)

For local LLM inference, set up vLLM:

```bash
# Pull vLLM image
docker pull vllm/vllm:latest

# Run vLLM with GPU
docker run --gpus all -v /models:/models -p 8000:8000 vllm/vllm:latest \
    --model meta-llama/Meta-Llama-3.1-70B-Instruct
```

## Usage

1. **Create a Knowledge Base**: Click "New Knowledge Base" and name your course
2. **Upload Documents**: Add PDFs, slides, or other course materials
3. **Start Chatting**: Ask questions about your course content
4. **Switch Modes**: Choose between "Helpful" and "Socratic" tutoring styles

## Tech Stack

- **Frontend**: Next.js 14, React, Tailwind CSS, shadcn/ui
- **Backend**: FastAPI, Python
- **Database**: PostgreSQL
- **Vector Store**: Qdrant (optional)
- **LLM**: vLLM with Llama 3.1

## License

MIT License - See LICENSE for details
