# Doc Reconstructor AI

AI system that reconstructs Google Docs from image batches using Gemini + vector memory.

## Features
- Drag & drop batch uploads
- Stateful document reconstruction
- Layout-consistent vector memory
- Google Docs export API
- Dockerized deployment
- CI/CD pipelines

## Stack
- FastAPI
- Next.js
- Google Gemini
- Sentence Transformers
- Google Docs API

## Run

cp .env.example .env

docker-compose -f infra/docker-compose.yml up --build

Frontend: http://localhost:3000  
Backend: http://localhost:8000/docs

# project structure
doc-reconstructor/
│
├── apps/
│   ├── backend/
│   │   ├── main.py
│   │   ├── routes/
│   │   │   ├── upload.py
│   │   │   ├── review.py
│   │   │   └── export.py
│   │   ├── services/
│   │   │   ├── pipeline.py
│   │   │   ├── gemini_service.py
│   │   │   ├── diff_service.py
│   │   │   └── vector_service.py
│   │   ├── core/config.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│
│   ├── frontend/
│   │   ├── pages/
│   │   │   ├── index.tsx
│   │   │   ├── review/[id].tsx
│   │   │   └── api/upload.ts
│   │   ├── components/
│   │   │   ├── DropZone.tsx
│   │   │   ├── ReviewPanel.tsx
│   │   │   └── DiffViewer.tsx
│   │   ├── lib/api.ts
│   │   ├── package.json
│   │   └── Dockerfile
│
├── packages/
│   ├── google-docs/
│   │   └── exporter.py
│   ├── vector-memory/
│   │   └── store.py
│
├── infra/
│   ├── docker-compose.yml
│
├── .github/workflows/
│   ├── backend.yml
│   └── frontend.yml
│
├── .env.example
├── Makefile
├── AGENTS.md
└── CLAUDE.md
├── .gitignore
└── README.md
