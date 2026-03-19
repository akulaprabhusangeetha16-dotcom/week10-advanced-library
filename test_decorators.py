from src.my_advanced_lib.core.decorators import retry, cache


def test_retry():
    @retry(max_attempts=2)
    def func():
        return 5

    assert func() == 5


def test_cache():
    count = {"c": 0}

    @cache
    def func(x):
        count["c"] += 1
        return x * 2

    func(2)
    func(2)

    assert count["c"] == 1