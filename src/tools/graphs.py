# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa
import math
import matplotlib.pyplot as plt

# function responsible for graphing the results, finding hidden constants, and displaying all of the gathered evidence
def graph_results(data):
    # variables
    brute_force_values_of_cn = []
    predicted_brute_force = []
    divide_and_conquer_values_of_cn = []
    predicted_divide_and_conquer = []
    sizes = []
    brute_force_times = []
    divide_and_conquer_times = []

    # grab data for brute force
    brute_force_data = data[0]
    # divide the time by the size and add the result to a new list
    for data_tuple in brute_force_data:
        brute_force_values_of_cn.append(data_tuple[1]/data_tuple[0])
        sizes.append(data_tuple[0])
        brute_force_times.append(data_tuple[1])
    # take the largest value, this is c_max
    brute_force_cmax = max(brute_force_values_of_cn)
    # create a list used for theoretical graph
    for data_tuple in brute_force_data:
        predicted_brute_force.append(data_tuple[0] * brute_force_cmax)

    # grab data for divide and conquer
    divide_and_conquer_data = data[1]
    # divide the time by log_3(size) and add the result to a new list
    for data_tuple in divide_and_conquer_data:
        divide_and_conquer_values_of_cn.append(data_tuple[1]/math.log(data_tuple[0], 3))
        divide_and_conquer_times.append(data_tuple[1])
    # take the largest value, this is c_max
    divide_and_conquer_cmax = max(divide_and_conquer_values_of_cn)
    # create a list used for theoretical graph
    for data_tuple in divide_and_conquer_data:
        predicted_divide_and_conquer.append(math.log(data_tuple[0], 3) * divide_and_conquer_cmax)

    # first graph comparison of both algorithms 
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, brute_force_times, marker="o", label="Brute Force")
    plt.plot(sizes, divide_and_conquer_times, marker="o", label="Divide and Conquer")
    plt.title("Running Time Comparison of Both Algorithms")
    plt.xlabel("Number of Coins in the Pile")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)
    
    # second graph written by justin
    plot_weighings(data)

    # third graph analysis of brute force theo vs simu
    plt.figure(figsize=(10,6))
    plt.plot(sizes, brute_force_times, marker="o", label="Measured")
    plt.plot(sizes, predicted_brute_force, linestyle="--", label="Predicted")
    plt.title("Brute Force: Measured vs Predicted Running Time")
    plt.xlabel("Number of Coins in the Pile")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)

    # fourth graph analysis of Divide and Conquer theo vs simu
    plt.figure(figsize=(10,6))
    plt.plot(sizes, divide_and_conquer_times, marker="o", label="Measured")
    plt.plot(sizes, predicted_divide_and_conquer, linestyle="--", label="Predicted")
    plt.title("Divide and Conquer: Measured vs Predicted Running Time")
    plt.xlabel("Number of Coins in the Pile")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)

    plt.show()

    return

# graph 2 from the design document: number of weighings versus input size, average and worst case runs.
def plot_weighings(data):
    # data tuples are (N, average_time, average_weighings, max_weighings)
    brute_force_data = data[0]
    divide_and_conquer_data = data[1]
    sizes = [data_tuple[0] for data_tuple in brute_force_data]

    for name, algorithm_data in (("Brute Force", brute_force_data), ("Divide and Conquer", divide_and_conquer_data)):
        plt.figure(figsize=(10, 6))
        plt.plot(sizes, [data_tuple[2] for data_tuple in algorithm_data], marker="o", label="Average")
        plt.plot(sizes, [data_tuple[3] for data_tuple in algorithm_data], marker="o", label="Worst Case")
        plt.title(f"{name}: Number of Weighings vs Input Size")
        plt.xlabel("Number of Coins in the Pile")
        plt.ylabel("Number of Weighings")
        plt.legend()
        plt.grid(axis="y")
        plt.ticklabel_format(style="plain", axis="y")
        plt.xticks(sizes)

    return
