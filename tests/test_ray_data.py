import time
import ray

# ---------- Regular Python Version ----------

def square_regular(x):
    time.sleep(1)
    return x * x


def run_regular(data):
    start = time.time()
    results = [square_regular(x) for x in data]
    end = time.time()
    print("Regular Python Results:", results)
    print(f"Regular Python Time: {end - start:.2f} seconds\n")


# ---------- Ray Version ----------

@ray.remote
def square_ray(x):
    time.sleep(1)
    return x * x


def run_ray(data):
    ray.init()

    start = time.time()

    futures = [square_ray.remote(x) for x in data]
    results = ray.get(futures)

    end = time.time()

    print("Ray Results:", results)
    print(f"Ray Time: {end - start:.2f} seconds\n")

    ray.shutdown()


# ---------- Run Both ----------

if __name__ == "__main__":
    data = list(range(5))

    print("\nRunning Regular Python...\n")
    run_regular(data)

    print("Running Ray...\n")
    run_ray(data)

    print("testing real time change")