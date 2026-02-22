import time
import ray


# =============================
# CPU-HEAVY WORKLOAD
# =============================

def cpu_heavy(x: int) -> int:
    total = 0
    for i in range(50_000_000):
        total += i
    return total + x


@ray.remote
def cpu_heavy_ray(x: int) -> int:
    total = 0
    for i in range(50_000_000):
        total += i
    return total + x


# =============================
# TINY WORKLOAD (BAD VERSION)
# =============================

def tiny(x: int) -> int:
    return x + 1


@ray.remote
def tiny_ray(x: int) -> int:
    return x + 1


# =============================
# TINY WORKLOAD (CHUNKED VERSION)
# =============================

@ray.remote
def tiny_chunk_ray(chunk):
    return [x + 1 for x in chunk]


# =============================
# RUN FUNCTIONS
# =============================

def run_cpu_heavy(data):
    print("\n=== CPU-HEAVY ===")

    start = time.time()
    results = [cpu_heavy(x) for x in data]
    print(f"[Regular] {time.time() - start:.3f}s")

    start = time.time()
    futures = [cpu_heavy_ray.remote(x) for x in data]
    results = ray.get(futures)
    print(f"[Ray]     {time.time() - start:.3f}s")


def run_tiny_bad(data):
    print("\n=== TINY (Bad: one task per element) ===")

    start = time.time()
    results = [tiny(x) for x in data]
    print(f"[Regular] {time.time() - start:.3f}s")

    start = time.time()
    futures = [tiny_ray.remote(x) for x in data]
    results = ray.get(futures)
    print(f"[Ray]     {time.time() - start:.3f}s")


def run_tiny_chunked(data, chunk_size=1000):
    print("\n=== TINY (Chunked) ===")

    # Split into chunks
    chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

    start = time.time()
    results = [x + 1 for x in data]
    print(f"[Regular] {time.time() - start:.3f}s")

    start = time.time()
    futures = [tiny_chunk_ray.remote(chunk) for chunk in chunks]
    results = ray.get(futures)

    # Flatten results
    results = [item for sublist in results for item in sublist]

    print(f"[Ray]     {time.time() - start:.3f}s")


# =============================
# MAIN
# =============================

if __name__ == "__main__":
    ray.init()

    data_cpu = list(range(4))
    run_cpu_heavy(data_cpu)

    data_tiny = list(range(10_000))
    run_tiny_bad(data_tiny)

    run_tiny_chunked(data_tiny, chunk_size=1000)

    ray.shutdown()