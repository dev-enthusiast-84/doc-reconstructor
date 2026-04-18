# Claude AI Assistant Configuration

## Project Overview

Doc Reconstructor is an AI system that reconstructs Google Docs from image batches using Gemini + vector memory.

## Structure

- **apps/backend**: FastAPI backend with AI services
- **apps/frontend**: Next.js UI for document uploads and review
- **packages**: Shared modules for Google Docs API and vector storage
- **infra**: Docker configuration

## Development

Use standard commands: `make dev`, `make build`, `make stop`