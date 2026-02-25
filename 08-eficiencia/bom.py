import time
import random
from collections import Counter


def find_duplicates(items: list) -> list:
    counts = Counter(items)
    return [item for item, count in counts.items() if count > 1]


if __name__ == "__main__":
    data = random.sample(range(1, 50_001), 50_000) + random.sample(range(1, 1_001), 500)
    random.shuffle(data)

    start = time.perf_counter()
    result = find_duplicates(data)
    end = time.perf_counter()

    print(f"Duplicatas encontradas: {len(result)}")
    print(f"Tempo: {end - start:.4f}s")
