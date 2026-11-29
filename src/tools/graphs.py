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
# brute force needs thousands of weighings and divide and conquer about ten, so each algorithm gets its own panel
def plot_weighings(data, output_dir="results", filename="weighings_vs_input_size.png"):
    import os
    import matplotlib
    matplotlib.use("Agg")  # save to a file without opening a window
    import matplotlib.pyplot as plt

    # data tuples are (N, average_time, average_weighings, max_weighings)
    brute_force_data = data[0]
    divide_and_conquer_data = data[1]
    n_values = [data_tuple[0] for data_tuple in brute_force_data]
    max_n = max(n_values)

    fig, (left, right) = plt.subplots(1, 2, figsize=(14, 5.5))
    panels = (
        (left, "Brute Force", brute_force_data),
        (right, "Divide & Conquer", divide_and_conquer_data),
    )
    for ax, name, algorithm_data in panels:
        ax.plot(n_values, [data_tuple[2] for data_tuple in algorithm_data], marker="o", color="#5B9BD5", label="Average")
        ax.plot(n_values, [data_tuple[3] for data_tuple in algorithm_data], marker="s", color="#ED7D31", label="Worst case")
        ax.set_title(f"{name}: Number of Weighings vs Input Size", fontsize=12)
        ax.set_xlabel("Number of Coins in the Pile")
        ax.set_ylabel("Number of Weighings")
        ax.set_xlim(0, max_n * 1.05)
        ax.set_ylim(bottom=0)
        ax.grid(True, color="#D9D9D9", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.legend(loc="lower right")
    # leave headroom above the divide and conquer worst case line so it does not touch the top of the panel
    right.set_ylim(0, max(data_tuple[3] for data_tuple in divide_and_conquer_data) + 2)

    fig.tight_layout()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, filename)
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved weighings graph to {path}")
    return path
