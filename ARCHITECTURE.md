# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Your Environment                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  IPEX GPU Acceleration                                  │  │
│  │  (Automatic - provides GPU speedup)                    │  │
│  │  - Intel Arc supported                                 │  │
│  │  - NVIDIA CUDA optional                                │  │
│  │  - AMD ROCm optional                                   │  │
│  └──────────────────────────────────────────────────────────┘  │
│                            ▲                                    │
│                            │                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Ollama Server (Port 11434)                             │  │
│  │  Path: C:\ollama-ipex-llm-2.3.0b20250725-win           │  │
│  │                                                         │  │
│  │  ▼ Uses Models From:                                   │  │
│  │  C:\Users\user\.ollama\models                          │  │
│  │  - llama2                                              │  │
│  │  - mistral                                             │  │
│  │  - other models...                                     │  │
│  └──────────────────────────────────────────────────────────┘  │
│                     ▲              ▼                            │
│          (HTTP API)  │ Port 11434   │                           │
│                      │              │                           │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  FastAPI Server (Port 8000)                             │  │
│  │  - /generate         - Text generation                  │  │
│  │  - /embed            - Embeddings                       │  │
│  │  - /health           - Health check                     │  │
│  │  - /api/v1/inference - Advanced inference              │  │
│  │  - /api/v1/finetune  - Fine-tuning jobs                │  │
│  └──────────────────────────────────────────────────────────┘  │
│                     ▲                                            │
│         (HTTP/REST)  │ Port 8000                               │
│                      │                                         │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Client Applications                                     │  │
│  │  - cURL / Postman                                       │  │
│  │  - Python requests                                      │  │
│  │  - JavaScript fetch                                     │  │
│  │  - Browser (http://localhost:8000/docs)                │  │
│  │  - Jupyter Notebooks                                    │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Deployment Architecture

```
YOUR WINDOWS MACHINE
├── Terminal 1: Run Ollama Server
│   └─ .\configs\run_ipex_ollama.ps1
│      ├─ Starts: C:\ollama-ipex-llm-2.3.0b20250725-win
│      ├─ Loads: C:\Users\user\.ollama\models
│      ├─ Listens: http://localhost:11434
│      └─ Provides: /api/generate, /api/embeddings, etc.
│
├── Terminal 2: Run FastAPI Server
│   └─ python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
│      ├─ Imports: configs/ollama_config.json
│      ├─ Connects to: http://localhost:11434
│      ├─ Listens: http://localhost:8000
│      └─ Provides: REST API with authentication
│
├── Terminal 3: Run Tests/Experiments
│   ├─ python test_integration.py
│   ├─ python tests/benchmark.py
│   ├─ python experiments/agent_env.py
│   └─ jupyter notebook experiments/context_engineering.ipynb
│
└── Terminal 4: Use API
    ├─ curl -X POST http://localhost:8000/generate ...
    ├─ python -c "import requests; ..."
    └─ Browser: http://localhost:8000/docs
```

## Data Flow

```
User Request
    │
    ▼
┌──────────────────────┐
│  FastAPI Server      │
│  Port 8000           │
│  ├─ Validate API Key │
│  ├─ Parse Request    │
│  └─ Format Response  │
└──────────────────────┘
    │
    ▼ (HTTP) Port 11434
┌──────────────────────┐
│  Ollama Server       │
│  ├─ Load Model       │
│  ├─ Process Input    │
│  ├─ Generate Output  │
│  └─ GPU Accelerated  │
└──────────────────────┘
    │
    ▼ (Return)
Response to User
```

## File Organization

```
Project Root (e:\backup\dev.all\cyber\model_optimize\ollama-project\)
│
├── 🚀 STARTUP SCRIPTS
│   ├── setup.ps1                    ← First time setup
│   ├── configs/run_ipex_ollama.ps1  ← Start Ollama
│   └── setup.bat                    ← Windows batch version
│
├── ⚙️ CONFIGURATION
│   └── configs/
│       ├── ollama_config.json       ← All settings here
│       └── gpu_env.sh               ← GPU config template
│
├── 🔌 API SERVER
│   └── api/
│       ├── server.py                ← Main FastAPI app
│       ├── auth.py                  ← Authentication
│       └── routes/
│           ├── inference.py         ← Generation endpoints
│           └── finetune.py          ← Fine-tuning
│
├── 🧪 EXPERIMENTS
│   └── experiments/
│       ├── context_engineering.ipynb ← Jupyter notebook
│       ├── rag_pipeline.py           ← RAG system
│       └── agent_env.py              ← AI agents
│
├── 📊 TESTING
│   ├── test_integration.py           ← Integration tester
│   └── tests/
│       ├── benchmark.py              ← Performance profiling
│       └── response_control.py       ← Quality assurance
│
├── 🐳 DEPLOYMENT
│   ├── Dockerfile                    ← Container image
│   ├── docker-compose.yml            ← Orchestration
│   └── requirements.txt              ← Python dependencies
│
└── 📚 DOCUMENTATION
    ├── SETUP_COMPLETE.md             ← What was set up
    ├── QUICK_START.md                ← 3-step guide
    ├── IPEX_INTEGRATION_GUIDE.md      ← Complete walkthrough
    ├── PATH_CONFIGURATION.md          ← How to update paths
    └── README.md                      ← Project overview
```

## Communication Channels

```
┌─────────────────────────────────────────────────────────┐
│  Ollama Server (11434)                                  │
├─────────────────────────────────────────────────────────┤
│  /api/generate      ← Text generation (streaming)       │
│  /api/embeddings    ← Embedding vectors                 │
│  /api/tags          ← List available models             │
│  /api/status        ← Server status                     │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│  FastAPI Server (8000)                                  │
├─────────────────────────────────────────────────────────┤
│  POST /generate            ← Main text generation       │
│  POST /embed               ← Embeddings                 │
│  GET /health               ← Health check               │
│  POST /api/v1/inference/*  ← Advanced inference         │
│  POST /api/v1/finetune/*   ← Fine-tuning jobs           │
│  GET /docs                 ← Interactive API docs       │
└─────────────────────────────────────────────────────────┘
```

## Your Setup vs Container Alternative

### Current (Recommended) ✓
```
Your Windows PC
├── IPEX Ollama (native) ➡ GPU acceleration ✓
├── FastAPI (native)     ➡ Full control ✓
└── Models local         ➡ Fast access ✓
```

### Alternative (Docker) if needed
```
Your Windows PC
├── Docker Desktop
│   └── API Container      ➡ Runs FastAPI
│       └── Connects to Your IPEX Ollama
└── Your IPEX Ollama       ➡ On host machine
```

## Performance Characteristics

```
IPEX Ollama (With GPU Acceleration)
├── Model Loading: ~1-5 seconds (cached)
├── Token Generation: ~10-100 ms per token (depends on GPU)
├── Memory Usage: Depends on model size
│   ├── 7B model: ~4-8 GB VRAM
│   ├── 13B model: ~8-16 GB VRAM
│   └── 70B model: ~40+ GB VRAM
│
└── GPU Utilization: 80-95% (with IPEX optimization)

Standard Ollama (No Acceleration)
├── Token Generation: ~100-500 ms per token
└── GPU Utilization: Lower, slower

Your Setup
└── IPEX optimized ➜ 2-5x faster generation than standard
```

## Next Architecture Stages

```
Phase 1: Current ✓ (DONE)
├── Ollama + IPEX GPU
├── FastAPI wrapper
└── Basic API access

Phase 2: Planned (Optional)
├── RAG Pipeline (LangChain + FAISS)
├── Vector database
└── Document retrieval

Phase 3: Advanced (Optional)  
├── Agent workflows
├── Multi-model orchestration
└── Fine-tuning pipeline

Phase 4: Production (Optional)
├── Kubernetes deployment
├── Load balancing
└── Monitoring & logging
```

## Summary

Your architecture is **already optimized** for:
- ✅ GPU acceleration (IPEX)
- ✅ Fast local model loading
- ✅ Flexible API access
- ✅ Easy testing & experimentation
- ✅ Scalable to containers/cloud

**No complex setup needed** - just run the 3 commands in QUICK_START.md!
