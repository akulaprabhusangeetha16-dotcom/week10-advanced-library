import time


def normal():
    return sum(range(1000000))


start = time.time()
normal()
print("Normal:", time.time() - start)