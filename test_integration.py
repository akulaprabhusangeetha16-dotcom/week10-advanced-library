from src.my_advanced_lib.core.decorators import cache
from src.my_advanced_lib.core.generators import batch_generator


def test_integration():
    @cache
    def process(x):
        return x * 2

    data = [1, 2, 3, 4]
    batches = list(batch_generator(iter(data), batch_size=2))

    result = [process(x) for batch in batches for x in batch]

    assert result == [2, 4, 6, 8]