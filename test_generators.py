from src.my_advanced_lib.core.generators import (
    fibonacci_generator,
    batch_generator,
    DataPipeline,
)


def test_fibonacci():
    gen = fibonacci_generator()
    result = [next(gen) for _ in range(5)]
    assert result == [0, 1, 1, 2, 3]


def test_batch():
    data = [1, 2, 3, 4, 5]
    batches = list(batch_generator(iter(data), batch_size=2))
    assert batches == [[1, 2], [3, 4], [5]]


def test_pipeline():
    pipeline = DataPipeline()
    pipeline.add_processor(lambda x: {**x, "a": x["a"] * 2})

    data = [{"a": 2}]
    result = list(pipeline.process(iter(data)))

    assert result == [{"a": 4}]