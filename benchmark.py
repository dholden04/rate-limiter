"""
Benchmark Rate Limiter Performance
Measures latency and throughput
"""

import time
import statistics
from fixed_window import FixedWindowRateLimiter
from token_bucket import TokenBucketRateLimiter


def benchmark_latency(limiter, name, num_requests=10000):
    """Measure latency per request"""
    print(f"\nBenchmarking {name}...")
    print(f"Running {num_requests} requests...")
    
    latencies = []
    user = "benchmark_user"
    #loop through requests
    for _ in range(num_requests):
        start = time.perf_counter()
        limiter.allow_request(user)
        end = time.perf_counter()
        #get latency
        latency_ms = (end - start) * 1000  # Convert to milliseconds
        latencies.append(latency_ms)
    
    # Calculate statistics
    avg_latency = statistics.mean(latencies)
    p50_latency = statistics.median(latencies)
    p95_latency = statistics.quantiles(latencies, n=20)[18] if len(latencies) > 20 else max(latencies)
    p99_latency = statistics.quantiles(latencies, n=100)[98] if len(latencies) > 100 else max(latencies)
    
    print(f"\n{name} Results:")
    print(f"  Total requests: {num_requests:,}")
    print(f"  Average latency: {avg_latency:.4f} ms")
    print(f"  P50 latency: {p50_latency:.4f} ms")
    print(f"  P95 latency: {p95_latency:.4f} ms")
    print(f"  P99 latency: {p99_latency:.4f} ms")
    
    # Calculate throughput
    total_time = sum(latencies) / 1000  # Convert to seconds
    throughput = num_requests / total_time
    print(f"  Throughput: {throughput:,.0f} req/sec")
    
    return {
        "avg_ms": avg_latency,
        "p50_ms": p50_latency,
        "p95_ms": p95_latency,
        "p99_ms": p99_latency,
        "throughput": throughput
    }#Return dict with relevant metrics


if __name__ == "__main__":
    print("="*60)
    print("RATE LIMITER PERFORMANCE BENCHMARK")
    print("="*60)
    
    # Benchmark Fixed Window
    fw_limiter = FixedWindowRateLimiter(max_requests=100000, window_second=60)
    fw_results = benchmark_latency(fw_limiter, "Fixed Window Counter", 10000)
    
    # Benchmark Token Bucket
    tb_limiter = TokenBucketRateLimiter(capacity=100000, refill_rate=1000)
    tb_results = benchmark_latency(tb_limiter, "Token Bucket", 10000)
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"\nFixed Window:")
    print(f"  ✓ P99 latency: {fw_results['p99_ms']:.4f} ms")
    print(f"  ✓ Throughput: {fw_results['throughput']:,.0f} req/sec")
    
    print(f"\nToken Bucket:")
    print(f"  ✓ P99 latency: {tb_results['p99_ms']:.4f} ms")
    print(f"  ✓ Throughput: {tb_results['throughput']:,.0f} req/sec")
    
    print("\n" + "="*60)
    print("Benchmark complete!")
    print("="*60)