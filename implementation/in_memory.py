
def _in_memory(num: int) -> int:
    cache = {0: 0, 1: 1}
    if num in cache:
        return cache[num]
    for n in range(2, num + 1):
        cache[n] = cache[n - 1] + cache[n - 2]
    return cache[num]
