# 🤖 RAG Document Q&A Platform

Production-ready Retrieval Augmented Generation platform.

## Features

- 📄 Multi-document support
- 🔍 Semantic search with FAISS
- 🤖 GPT-4 powered answers
- ⚡ Real-time processing
- 📊 Analytics dashboard

## Quick Start

```bash
# Clone repository
git clone https://github.com/devsuthar1104/rag-document-qa-platform.git
cd rag-document-qa-platform

# Start with Docker
docker-compose up -d

# Access
# Frontend: http://localhost:8501
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

## Tech Stack

- FastAPI, LangChain, OpenAI GPT-4
- FAISS vector database
- Streamlit frontend
- PostgreSQL, Redis
- Docker, Kubernetes

## Development

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend
cd frontend
pip install -r requirements.txt
streamlit run streamlit_app.py

# Tests
pytest backend/tests/ -v
```

## License

MIT License - Dev Suthar

## Contact

- GitHub: [@devsuthar1104](https://github.com/devsuthar1104)
- LinkedIn: [Dev Suthar](https://linkedin.com/in/devsuthar)
