# Ollama Project README

## Project Overview

A complete Ollama integration project with FastAPI wrapper, RAG pipeline, agent workflows, and comprehensive testing infrastructure.

## Project Structure

```
ollama-project/
├── api/
│   ├── server.py              # FastAPI wrapper for Ollama
│   ├── auth.py                # API key validation
│   └── routes/
│       ├── inference.py       # Inference endpoints
│       └── finetune.py        # Fine-tuning endpoints
├── experiments/
│   ├── context_engineering.ipynb  # Jupyter notebook for prompt tests
│   ├── rag_pipeline.py            # LangChain + FAISS integration
│   └── agent_env.py               # Agent workflows
├── configs/
│   ├── ollama_config.json     # Model parameters
│   └── gpu_env.sh             # GPU environment setup
├── docker/
│   └── Dockerfile             # Container configuration
├── tests/
│   ├── benchmark.py           # GPU profiling
│   └── response_control.py    # Response validation
├── docker-compose.yml         # Container orchestration
└── requirements.txt           # Python dependencies
```

## Installation

### Prerequisites
- Python 3.9+
- Docker (optional, for containerization)
- NVIDIA GPU with CUDA (optional, for GPU acceleration)

### Setup Steps

1. **Install dependencies**
```bash
pip install -r requirements.txt
```

2. **Load GPU environment variables** (Linux/macOS)
```bash
source configs/gpu_env.sh
```

3. **Start Ollama server**
```bash
ollama serve
```

4. **Start FastAPI server** (in another terminal)
```bash
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
```

## Docker Setup (Alternative)

```bash
docker-compose up -d
```

This will start both Ollama and FastAPI servers.

## Quick Start

### 1. Generate Text
```bash
curl -X POST http://localhost:8000/generate \
  -H "X-Token: sk-default-key-for-development" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is machine learning?",
    "model": "llama2"
  }'
```

### 2. Run Experiments
```bash
jupyter notebook experiments/context_engineering.ipynb
```

### 3. Run Benchmarks
```bash
python tests/benchmark.py
```

### 4. Validate Responses
```bash
python tests/response_control.py
```

## Configuration

Edit `configs/ollama_config.json` to customize:
- Model parameters (temperature, context length, etc.)
- API settings (host, port, timeout)
- RAG settings (chunk size, vector store path)

## Features

- **FastAPI Wrapper**: RESTful API for Ollama models
- **Authentication**: API key validation
- **RAG Pipeline**: LangChain + FAISS integration for retrieval-augmented generation
- **Agent Workflows**: Autonomous agent execution
- **GPU Profiling**: Performance benchmarking and monitoring
- **Response Control**: Quality assurance and validation
- **Docker Support**: Easy containerization and deployment

## API Endpoints

- `GET /health` - Health check
- `POST /generate` - Text generation
- `POST /embed` - Text embedding
- `POST /api/v1/inference/generate` - Advanced inference
- `GET /api/v1/inference/models` - List available models
- `POST /api/v1/finetune/start` - Start fine-tuning job
- `GET /api/v1/finetune/status/{job_id}` - Get job status

## Testing

### Unit Tests
```bash
pytest tests/ -v
```

### Coverage
```bash
pytest tests/ --cov=api --cov=experiments
```

## Development

### Add New Routes
Create new router files in `api/routes/` and import in `server.py`

### Add New Models
Update `configs/ollama_config.json` with model parameters

### Extend RAG
Modify `experiments/rag_pipeline.py` with custom document loaders or retrievers

## Performance Tuning

1. Adjust `num_threads` in ollama_config.json
2. Set `CUDA_VISIBLE_DEVICES` for GPU selection
3. Configure memory limits in docker-compose.yml
4. Tune embedding batch size for RAG

## Troubleshooting

- **Connection refused**: Ensure Ollama server is running on 11434
- **CUDA errors**: Install appropriate NVIDIA drivers and CUDA toolkit
- **Memory issues**: Reduce batch size or context length

## References

- [Ollama Documentation](https://ollama.ai)
- [FastAPI](https://fastapi.tiangolo.com)
- [LangChain](https://python.langchain.com)
- [FAISS](https://github.com/facebookresearch/faiss)

## License

MIT License
