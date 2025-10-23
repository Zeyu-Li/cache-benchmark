from functools import cache

@cache
def _func_cache(num: int) -> int:
    if num <= 1:
        return 1
    return _func_cache(num - 1) + _func_cache(num - 2)