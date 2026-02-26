"""
GPU Profiling and Performance Benchmarking
"""
import time
import logging
import json
from typing import Dict, List, Any
import requests
from datetime import datetime
import psutil
import subprocess

logger = logging.getLogger(__name__)

class GPUProfiler:
    """Profile GPU usage and performance metrics"""
    
    def __init__(self):
        """Initialize GPU profiler"""
        self.metrics = []
        self.start_time = None
    
    def get_gpu_info(self) -> Dict[str, Any]:
        """
        Get GPU information using nvidia-smi
        
        Returns:
            GPU information dictionary
        """
        try:
            result = subprocess.run(
                ['nvidia-smi', '--query-gpu=name,memory.total,memory.used,utilization.gpu', '--format=csv,noheader'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if lines:
                    parts = lines[0].split(', ')
                    return {
                        "gpu_name": parts[0],
                        "total_memory_mb": parts[1],
                        "used_memory_mb": parts[2],
                        "utilization_percent": parts[3]
                    }
            
            return {"error": "Unable to query GPU"}
        
        except FileNotFoundError:
            logger.warning("nvidia-smi not found. GPU monitoring unavailable.")
            return {"error": "nvidia-smi not available"}
        except Exception as e:
            logger.error(f"Error getting GPU info: {str(e)}")
            return {"error": str(e)}
    
    def get_system_stats(self) -> Dict[str, Any]:
        """
        Get system resource statistics
        
        Returns:
            System stats dictionary
        """
        return {
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "available_memory_mb": psutil.virtual_memory().available // (1024 * 1024),
            "timestamp": datetime.now().isoformat()
        }
    
    def benchmark_inference(self, prompt: str, model: str = "llama2", iterations: int = 5) -> Dict[str, Any]:
        """
        Benchmark model inference latency
        
        Args:
            prompt: Input prompt
            model: Model name
            iterations: Number of iterations
        
        Returns:
            Benchmark results
        """
        latencies = []
        tokens_per_sec = []
        
        logger.info(f"Starting benchmark with {iterations} iterations")
        
        for i in range(iterations):
            try:
                start_time = time.time()
                
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=300
                )
                
                elapsed = time.time() - start_time
                latencies.append(elapsed)
                
                if response.status_code == 200:
                    result = response.json()
                    # Calculate tokens per second
                    if "eval_count" in result and elapsed > 0:
                        tps = result["eval_count"] / elapsed
                        tokens_per_sec.append(tps)
                
                logger.info(f"Iteration {i+1}/{iterations}: {elapsed:.2f}s")
            
            except Exception as e:
                logger.error(f"Benchmark iteration {i+1} failed: {str(e)}")
        
        # Calculate statistics
        if latencies:
            return {
                "model": model,
                "prompt_length": len(prompt),
                "iterations": len(latencies),
                "latency_stats": {
                    "min": min(latencies),
                    "max": max(latencies),
                    "mean": sum(latencies) / len(latencies),
                    "total": sum(latencies)
                },
                "tokens_per_sec": {
                    "mean": sum(tokens_per_sec) / len(tokens_per_sec) if tokens_per_sec else 0,
                    "samples": len(tokens_per_sec)
                },
                "timestamp": datetime.now().isoformat()
            }
        else:
            return {"error": "No successful benchmark iterations"}
    
    def memory_profiling(self, prompt: str, model: str = "llama2") -> Dict[str, Any]:
        """
        Profile memory usage during inference
        
        Args:
            prompt: Input prompt
            model: Model name
        
        Returns:
            Memory profiling results
        """
        pre_stats = self.get_system_stats()
        gpu_pre = self.get_gpu_info()
        
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=300
            )
            
            post_stats = self.get_system_stats()
            gpu_post = self.get_gpu_info()
            
            return {
                "model": model,
                "cpu_usage_delta": post_stats["cpu_percent"] - pre_stats["cpu_percent"],
                "memory_usage_delta": post_stats["memory_percent"] - pre_stats["memory_percent"],
                "gpu_before": gpu_pre,
                "gpu_after": gpu_post,
                "timestamp": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Memory profiling failed: {str(e)}")
            return {"error": str(e)}

class PerformanceBenchmark:
    """Comprehensive performance benchmarking suite"""
    
    def __init__(self, output_file: str = "benchmark_results.json"):
        """
        Initialize benchmarking suite
        
        Args:
            output_file: Output file for results
        """
        self.profiler = GPUProfiler()
        self.output_file = output_file
        self.results = {}
    
    def run_full_benchmark(self) -> Dict[str, Any]:
        """
        Run complete benchmark suite
        
        Returns:
            Complete benchmark results
        """
        logger.info("Starting comprehensive benchmark suite")
        
        test_prompts = [
            "What is machine learning?",
            "Explain neural networks in detail.",
            "How does transformers architecture work?"
        ]
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "benchmarks": []
        }
        
        for prompt in test_prompts:
            logger.info(f"Benchmarking: {prompt[:30]}...")
            
            benchmark = self.profiler.benchmark_inference(prompt, iterations=3)
            memory = self.profiler.memory_profiling(prompt)
            
            if "error" not in benchmark:
                benchmark["memory"] = memory
                results["benchmarks"].append(benchmark)
        
        return results
    
    def save_results(self, results: Dict[str, Any]):
        """
        Save benchmark results to file
        
        Args:
            results: Results dictionary
        """
        try:
            with open(self.output_file, 'w') as f:
                json.dump(results, f, indent=2, default=str)
            logger.info(f"Results saved to {self.output_file}")
        except Exception as e:
            logger.error(f"Error saving results: {str(e)}")

# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    benchmark = PerformanceBenchmark()
    results = benchmark.run_full_benchmark()
    benchmark.save_results(results)
    
    print(json.dumps(results, indent=2, default=str))
