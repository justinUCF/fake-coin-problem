# imports
import time

# timing method used to time a given algorithm with specified number of coins
def stopwatch(prefix, algorithm, coins):
    start = time.perf_counter_ns()
    result = algorithm(prefix, coins)
    elapsed = time.perf_counter_ns() - start
    return result, elapsed
    