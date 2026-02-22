import time
import ray


@ray.remote
class Counter:
    def __init__(self):
        print("Actor started")
        self.value = 0

    def increment(self):
        self.value += 1
        return self.value

    def get(self):
        return self.value


if __name__ == "__main__":
    ray.init()

    counter = Counter.remote()

    print(ray.get(counter.increment.remote()))
    print(ray.get(counter.increment.remote()))
    print(ray.get(counter.get.remote()))

    ray.shutdown()