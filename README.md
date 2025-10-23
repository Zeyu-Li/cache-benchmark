# Cache Benchmark

Testing the caching using fibonacci series

## Findings

Always use the new functools cache from 3.9 if you can because it is 2x as fast as lru_cache.

![graph](img/graph.png)

```
Function: _lru_cache, Average Time over 100 passes: 0.000127 seconds
Function: _func_cache, Average Time over 100 passes: 0.000054 seconds
Function: _in_memory, Average Time over 100 passes: 0.003784 seconds
Function: _in_memory_recur, Average Time over 100 passes: 0.003658 seconds
```

## Limitations

Because some of the implementations use recursion, stack overflow is imminent after a certain amount. 
