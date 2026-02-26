#!/bin/bash
# GPU Environment Setup for Ollama with IPEX Acceleration

# ===============================================
# IPEX PATH CONFIGURATION
# ===============================================
# Point to your IPEX-accelerated Ollama installation
export IPEX_PATH="/c/ollama-ipex-llm-2.3.0b20250725-win"
export OLLAMA_MODELS="${HOME}/.ollama/models"

# ===============================================
# GPU ACCELERATION - Choose one based on your hardware
# ===============================================

# Option 1: Intel Arc GPU (XPU) - Recommended for IPEX
# export IPEX_XPU_DEVICE=0

# Option 2: NVIDIA GPU with CUDA
# export CUDA_VISIBLE_DEVICES=0
# export CUDA_HOME=/usr/local/cuda
# export LD_LIBRARY_PATH=$CUDA_HOME/lib64:$LD_LIBRARY_PATH

# Option 3: AMD GPU with ROCm
# export HIP_VISIBLE_DEVICES=0
# export ROCM_HOME=/opt/rocm
# export LD_LIBRARY_PATH=$ROCM_HOME/lib:$LD_LIBRARY_PATH

# ===============================================
# CPU THREADING (Enable for better performance)
# ===============================================
export OMP_NUM_THREADS=8
export OPENBLAS_NUM_THREADS=8
export MKL_NUM_THREADS=8
export VECLIB_MAXIMUM_THREADS=8

# ===============================================
# OLLAMA SERVER CONFIGURATION
# ===============================================
export OLLAMA_HOST=0.0.0.0:11434
export OLLAMA_KEEP_ALIVE=10m

# Model execution parameters
export OLLAMA_NUM_PREDICT=256
export OLLAMA_TEMPERATURE=0.7
export OLLAMA_TOP_P=0.9

# ===============================================
# PYTHON/API CONFIGURATION
# ===============================================
export PYTHONUNBUFFERED=1
export PYTHONDONTWRITEBYTECODE=1

export API_HOST=0.0.0.0
export API_PORT=8000
export API_WORKERS=4
export API_LOG_LEVEL=INFO

# ===============================================
# RAG CONFIGURATION
# ===============================================
export VECTOR_STORE_PATH=./data/vector_store
export DOCUMENT_PATH=./data/documents
export CHUNK_SIZE=1000

# ===============================================
# DEBUG AND LOGGING
# ===============================================
export DEBUG=0
export LOG_LEVEL=INFO

# ===============================================
# Print Configuration Summary
# ===============================================
echo "=========================================="
echo "IPEX Ollama Environment Configuration"
echo "=========================================="
echo ""
echo "IPEX Setup:"
echo "  IPEX Path:         $IPEX_PATH"
echo "  Models Path:       $OLLAMA_MODELS"
echo ""
echo "Server Configuration:"
echo "  Ollama Host:       $OLLAMA_HOST"
echo "  API Host:Port:     $API_HOST:$API_PORT"
echo "  API Workers:       $API_WORKERS"
echo ""
echo "Thread Configuration:"
echo "  OMP Threads:       $OMP_NUM_THREADS"
echo "  MKL Threads:       $MKL_NUM_THREADS"
echo ""
echo "=========================================="

