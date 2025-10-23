def _no_cache(num: int) -> int:
    if num <= 1:
        return 1
    return _no_cache(num - 1) + _no_cache(num - 2)