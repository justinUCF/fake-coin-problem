# imports
from tools import scale
from tools.timer import stopwatch
from tools.coins import initialize_coins
from tools.results import print_results
from brute_force.brute_force import brute_force
from divide_and_conquer.divide_and_conquer import divide_and_conquer
from scipy.stats import sigmaclip

def experiment():
    # constants
    NUMBER_OF_COINS = [1000, 3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000, 19000, 21000, 23000, 25000, 27000]
    NUMBER_OF_RUNS = 1000

    # variables
    divide_and_conquer_data = [] # array of tuples (N, average_time)
    brute_force_data = [] # array of tuples (N, average_time)
    current_run = 0
    brute_force_run_times = [] # list of averages per pile of coins (1000 averages, we take the statistical best average leaving out outliers.)
    divide_and_conquer_run_times = []
    current_brute_force_run_time = 0
    current_divide_and_conquer_run_time = 0
    selected_average = 0
    clean_run_times = []
    prefix = []

    # outer loop increases coin coint
    for coin_pile in NUMBER_OF_COINS:
        # inner loop runs 1000 times per number of coins to produce enough data to take an accurate average running time at each increased number of coins
        brute_force_run_times = []
        divide_and_conquer_run_times = []
        while current_run < NUMBER_OF_RUNS:
            # at each run initialize a pile of coins with the given coin coint. Get the coin pile and it's respective prefix array
            prefix, current_coin_pile = initialize_coins(coin_pile)
            # at each run of the algorithm, get the result (not needed) and the time it took (needed) then store that time in running average
            result, current_brute_force_run_time = stopwatch(prefix, brute_force, current_coin_pile)
            # warm up divide and conquer to optimize measured time (increasing the accuracy of the time measured for divide and conquer to complete)
            for i in range(3):
                warm_up = divide_and_conquer(prefix, current_coin_pile)
            result, current_divide_and_conquer_run_time = stopwatch(prefix, divide_and_conquer, current_coin_pile)
            brute_force_run_times.append(current_brute_force_run_time)
            divide_and_conquer_run_times.append(current_divide_and_conquer_run_time)
            current_run += 1 
        # before iterating again, I want to find the best statistically accurate average of the above list of times (runnning_average)
        # find the average for brute force
        clean_run_times = sigmaclip(brute_force_run_times, low= 3.0, high = 3.0)
        selected_average = float(clean_run_times.clipped.mean())
        brute_force_data.append((coin_pile, selected_average))
        # find the average for divide and conquer
        clean_run_times = sigmaclip(divide_and_conquer_run_times, low= 3.0, high = 3.0)
        selected_average = float(clean_run_times.clipped.mean())
        divide_and_conquer_data.append((coin_pile, selected_average))
        # reset counter
        current_run = 0
    return brute_force_data, divide_and_conquer_data