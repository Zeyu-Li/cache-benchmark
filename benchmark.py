"""
A benchmark script to compare different caching strategies for computing Fibonacci numbers.

A plot of execution time vs. Fibonacci number index will be generated too.
"""
import time
import sys
import matplotlib.pyplot as plt
from implementation.no_cache import _no_cache as no_cache_func
from implementation.lru_cache import _lru_cache as lru_cache_func
from implementation.func_cache import _func_cache as func_cache_func
from implementation.in_memory import _in_memory as in_memory_func
from implementation.in_memory_recur import _in_memory_recur as in_memory_recur_func

def runner_wrapper(func: callable, num: int) -> float:
    start_time = time.perf_counter()
    func(num)
    end_time = time.perf_counter()

    return end_time - start_time


def main():
    PASSES = 100
    ITERATIONS = 10_000 # if over ~12000, will get segfault on recursive depths 
    RECURSION_DEPTH = 100_000
    sys.setrecursionlimit(RECURSION_DEPTH)

    functions = [lru_cache_func, func_cache_func, in_memory_func, in_memory_recur_func]
    results = {func.__name__: [] for func in functions}

    for i in range(PASSES):
        for func in functions:
            exec_time = runner_wrapper(func, ITERATIONS)
            results[func.__name__].append(exec_time)

    for func_name, times in results.items():
        avg_time = sum(times) / len(times)
        print(f"Function: {func_name}, Average Time over {PASSES} passes: {avg_time:.6f} seconds")

    # discard the largest one because it is initialization overhead with JIT
    for func_name in results:
        results[func_name].sort()
        results[func_name] = results[func_name][:-1]
    
    plt.figure(figsize=(10, 6))
    for func_name, times in results.items():
        plt.plot(range(1, PASSES), times, label=func_name)
    plt.xlabel('Passes')
    plt.ylabel('Execution Time (seconds)')
    plt.title(f'Fibonacci Computation Time for n={ITERATIONS}')
    plt.legend(results.keys())
    plt.show()

if __name__ == "__main__":
    main()
