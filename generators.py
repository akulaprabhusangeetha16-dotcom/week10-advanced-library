from typing import Iterator, Any, Callable


# 🔁 SIMPLE GENERATOR
def fibonacci_generator() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# 📦 BATCH GENERATOR
def batch_generator(iterable: Iterator[Any], batch_size: int = 3) -> Iterator[list]:
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


# ⚙️ DATA PIPELINE (IMPORTANT)
class DataPipeline:
    def __init__(self):
        self.processors: list[Callable] = []

    def add_processor(self, func: Callable):
        self.processors.append(func)
        return self

    def process(self, data: Iterator[dict]) -> Iterator[dict]:
        for item in data:
            for processor in self.processors:
                item = processor(item)
            yield item