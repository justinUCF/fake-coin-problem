# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

import math
import matplotlib.pyplot as plt

# Function responsible for graphing the results, finding hidden constants, and displaying all of the gathered evidence.
def graph_results(data):
    # Variables
    brute_force_values_of_cn = []
    predicted_brute_force = []
    divide_and_conquer_values_of_cn = []
    predicted_divide_and_conquer = []
    sizes = []
    brute_force_times = []
    divide_and_conquer_times = []
    brute_force_percent_differences = []
    divide_and_conquer_percent_differences = []

    # Grab data for brute force.
    brute_force_data = data[0]
    # Divide the time by the size and add the result to a new list.
    for data_tuple in brute_force_data:
        brute_force_values_of_cn.append(data_tuple[1]/data_tuple[0])
        sizes.append(data_tuple[0])
        brute_force_times.append(data_tuple[1])
    
    # Take the largest value, this is c_max.
    brute_force_cmax = max(brute_force_values_of_cn)

    # Create a list used for theoretical graph.
    for data_tuple in brute_force_data:
        predicted_brute_force.append(data_tuple[0] * brute_force_cmax)

    # Grab data for divide and conquer.
    divide_and_conquer_data = data[1]

    # Divide the time by log_3(size) and add the result to a new list.
    for data_tuple in divide_and_conquer_data:
        divide_and_conquer_values_of_cn.append(data_tuple[1]/math.log(data_tuple[0], 3))
        divide_and_conquer_times.append(data_tuple[1])

    # Take the largest value, this is c_max.
    divide_and_conquer_cmax = max(divide_and_conquer_values_of_cn)

    # Create a list used for theoretical graph.
    for data_tuple in divide_and_conquer_data:
        predicted_divide_and_conquer.append(math.log(data_tuple[0], 3) * divide_and_conquer_cmax)

    # Build lists used in tables.
    for i in range(len(sizes)):
        brute_force_percent_differences.append(100*(predicted_brute_force[i] - brute_force_times[i]) / predicted_brute_force[i])
        divide_and_conquer_percent_differences.append(100*(predicted_divide_and_conquer[i] - divide_and_conquer_times[i]) / predicted_divide_and_conquer[i])
    
    # Get averages for both algorithms.
    brute_force_average_difference = sum(brute_force_percent_differences) / len(brute_force_percent_differences)
    divide_and_conquer_average_difference = sum(divide_and_conquer_percent_differences) / len(divide_and_conquer_percent_differences)

    # Build tables.
    brute_force_table_rows = []
    divide_and_conquer_table_rows = []

    for i in range(len(sizes)):
        brute_force_table_rows.append([f"{sizes[i]:,}", f"{brute_force_times[i]:,.0f}", f"{brute_force_values_of_cn[i]:.2f}", f"{predicted_brute_force[i]:,.0f}", f"{brute_force_percent_differences[i]:.2f}"])
        divide_and_conquer_table_rows.append([f"{sizes[i]:,}", f"{divide_and_conquer_times[i]:,.0f}", f"{divide_and_conquer_values_of_cn[i]:.2f}", f"{predicted_divide_and_conquer[i]:,.0f}", f"{divide_and_conquer_percent_differences[i]:.2f}"])
    
    brute_force_table_rows.append(["c_max", "", f"{brute_force_cmax:.2f}", "", ""])
    brute_force_table_rows.append(["Average", "", "", "", f"{brute_force_average_difference:.2f}"])

    divide_and_conquer_table_rows.append(["c_max", "", f"{divide_and_conquer_cmax:.2f}", "", ""])
    divide_and_conquer_table_rows.append(["Average", "", "", "", f"{divide_and_conquer_average_difference:.2f}"])

    # Divide each size by 1000 for easy display.
    sizes = [(x / 1000) for x in sizes]

    # First graph comparison of both algorithms.
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, brute_force_times, marker="o", label="Brute Force")
    plt.plot(sizes, divide_and_conquer_times, marker="o", label="Divide and Conquer")
    plt.title("Running Time Comparison of Both Algorithms")
    plt.xlabel("Number of Coins in the Pile (per thousand)")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)
    
    # Second graph written by justin.
    plot_weighings(data)

    # Third graph analysis of brute force predicted vs simulation with table for c(n).
    plt.figure(figsize=(16,6))
    plt.subplot(1,2,1)
    plt.axis("off")
    plt.title("Brute Force: Hidden Constant and % Difference")
    table = plt.table(cellText=brute_force_table_rows, colLabels=["Coins", "Measured (ns)", "c(n)", "Predicted (ns)", "% Difference"], loc="center", cellLoc="center")
    table.scale(1, 1.5)
    plt.subplot(1, 2, 2)
    plt.plot(sizes, brute_force_times, marker="o", label="Measured")
    plt.plot(sizes, predicted_brute_force, linestyle="--", label="Predicted")
    plt.title("Brute Force: Measured vs Predicted Running Time")
    plt.xlabel("Number of Coins in the Pile (per thousand)")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)

    # Fourth graph analysis of Divide and Conquer predicted vs simulatoin with table for c(n).
    plt.figure(figsize=(16,6))
    plt.subplot(1,2,1)
    plt.axis("off")
    plt.title("Divide and Conquer: Hidden Constant and % Difference")
    table = plt.table(cellText=divide_and_conquer_table_rows, colLabels=["Coins", "Measured (ns)", "c(n)", "Predicted (ns)", "% Difference"], loc="center", cellLoc="center")
    table.scale(1, 1.5)
    plt.subplot(1, 2, 2)
    plt.plot(sizes, divide_and_conquer_times, marker="o", label="Measured")
    plt.plot(sizes, predicted_divide_and_conquer, linestyle="--", label="Predicted")
    plt.title("Divide and Conquer: Measured vs Predicted Running Time")
    plt.xlabel("Number of Coins in the Pile (per thousand)")
    plt.ylabel("Running Time in Nanoseconds")
    plt.legend()
    plt.grid(axis="y")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(sizes)

    plt.show()

    return

# Graph 2 from the design document: number of weighings versus input size, average and worst case runs.
def plot_weighings(data):
    # Called in experiment.py.
    # Data tuples are (N, average_time, average_weighings, max_weighings).
    brute_force_data = data[0]
    divide_and_conquer_data = data[1]
    sizes = [data_tuple[0] for data_tuple in brute_force_data]
    sizes = [(x / 1000) for x in sizes]
    for name, algorithm_data in (("Brute Force", brute_force_data), ("Divide and Conquer", divide_and_conquer_data)):
        plt.figure(figsize=(10, 6))
        plt.plot(sizes, [data_tuple[2] for data_tuple in algorithm_data], marker="o", label="Average")
        plt.plot(sizes, [data_tuple[3] for data_tuple in algorithm_data], marker="o", label="Worst Case")
        plt.title(f"{name}: Number of Weighings vs Input Size")
        plt.xlabel("Number of Coins in the Pile (per thousand)")
        plt.ylabel("Number of Weighings")
        plt.legend()
        plt.grid(axis="y")
        plt.ticklabel_format(style="plain", axis="y")
        plt.xticks(sizes)

    return
