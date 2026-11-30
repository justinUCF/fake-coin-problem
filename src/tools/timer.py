# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

import time

# Timing method used to time a given algorithm with specified number of coins
def stopwatch(prefix, algorithm, coins):
    start = time.perf_counter_ns()
    result = algorithm(prefix, coins)
    elapsed = time.perf_counter_ns() - start
    return result, elapsed
    