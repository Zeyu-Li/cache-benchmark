from functools import lru_cache

@lru_cache
def _lru_cache(num: int) -> int:
    if num <= 1:
        return 1
    return _lru_cache(num - 1) + _lru_cache(num - 2)