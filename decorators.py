import time
import functools
from typing import Callable, TypeVar

T = TypeVar("T")


class RetryError(Exception):
    pass


def retry(max_attempts: int = 3):
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    time.sleep(1)
            raise RetryError("Failed after retries")

        return wrapper
    return decorator


def timer(func: Callable[..., T]) -> Callable[..., T]:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Time: {end - start:.4f}s")
        return result

    return wrapper


def cache(func: Callable[..., T]) -> Callable[..., T]:
    memory = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args in memory:
            return memory[args]
        result = func(*args)
        memory[args] = result
        return result

    return wrapper