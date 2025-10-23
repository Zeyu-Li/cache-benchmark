
def _in_memory_recur(num: int) -> int:
    cache = {}
    def fib(n: int) -> int:
        if n in cache:
            return cache[n]
        if n <= 1:
            return 1
        result = fib(n - 1) + fib(n - 2)
        cache[n] = result
        return result
    return fib(num)
