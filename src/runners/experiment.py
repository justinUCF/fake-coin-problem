# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

from tools import scale
from tools.timer import stopwatch
from tools.coins import initialize_coins
from brute_force.brute_force import brute_force
from divide_and_conquer.divide_and_conquer import divide_and_conquer
from scipy.stats import sigmaclip

def experiment():
    # Constants
    NUMBER_OF_COINS = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 11000, 12000, 13000, 14000, 15000]
    NUMBER_OF_RUNS = 1000

    # Variables
    divide_and_conquer_data = [] # array of tuples (N, average_time, average_weighings, max_weighings)
    brute_force_data = [] # array of tuples (N, average_time, average_weighings, max_weighings)
    current_run = 0
    brute_force_run_times = []
    divide_and_conquer_run_times = []
    current_brute_force_run_time = 0
    current_divide_and_conquer_run_time = 0
    selected_average = 0
    clean_run_times = []
    prefix = []

    # Increase coin count.
    for coin_pile in NUMBER_OF_COINS:
        # Inner loop runs 1000 times per number of coins to produce enough data to take an accurate average running time
        brute_force_run_times = []
        divide_and_conquer_run_times = []

        # Number of weighings each run took.
        brute_force_weighings = []
        divide_and_conquer_weighings = []

        while current_run < NUMBER_OF_RUNS:
            # Initialize a pile of coins with the given coin coint.
            # Get the coin pile and it's respective prefix array.
            prefix, current_coin_pile = initialize_coins(coin_pile)

            # Reset the weighing counter so only this brute force run is counted (done outside the stopwatch so timing is unaffected)
            scale.weighings = 0

            # at each run of the algorithm, get the result (not needed) and the time it took (needed) then store that time in running average
            _, current_brute_force_run_time = stopwatch(prefix, brute_force, current_coin_pile)
            brute_force_weighings.append(scale.weighings)

            # warm up divide and conquer to optimize measured time (increasing the accuracy of the time measured for divide and conquer to complete)
            for i in range(3):
                divide_and_conquer(prefix, current_coin_pile)

            # Reset after the warm up so its weighings are not counted, only the timed run
            scale.weighings = 0

            _, current_divide_and_conquer_run_time = stopwatch(prefix, divide_and_conquer, current_coin_pile)
            divide_and_conquer_weighings.append(scale.weighings)

            brute_force_run_times.append(current_brute_force_run_time)
            divide_and_conquer_run_times.append(current_divide_and_conquer_run_time)
            current_run += 1

        # before iterating again, I want to find the best statistically accurate average of the above list of times (runnning_average)
        # find the average for brute force
        clean_run_times = sigmaclip(brute_force_run_times, low= 2.0, high = 2.0)
        selected_average = float(clean_run_times.clipped.mean())
        brute_force_data.append((coin_pile, selected_average, sum(brute_force_weighings) / NUMBER_OF_RUNS, max(brute_force_weighings)))

        # find the average for divide and conquer
        clean_run_times = sigmaclip(divide_and_conquer_run_times, low= 2.0, high = 2.0)
        selected_average = float(clean_run_times.clipped.mean())
        divide_and_conquer_data.append((coin_pile, selected_average, sum(divide_and_conquer_weighings) / NUMBER_OF_RUNS, max(divide_and_conquer_weighings)))

        # reset counter
        current_run = 0
    return brute_force_data, divide_and_conquer_data
    