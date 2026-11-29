# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa
import math

# function responsible for graphing the results, finding hidden constants, and displaying all of the gathered evidence
def graph_results(data):
    # variables
    brute_force_values_of_cn = []
    predicted_brute_force = []
    divide_and_conquer_values_of_cn = []
    predicted_divide_and_conquer = []

    # grab data for brute force
    brute_force_data = data[0]
    # divide the time by the size and add the result to a new list
    for data_tuple in brute_force_data:
        brute_force_values_of_cn.append(data_tuple[1]/data_tuple[0])
    # take the largest value, this is c_max
    brute_force_cmax = max(brute_force_values_of_cn)
    for data_tuple in brute_force_data:
        predicted_brute_force.append(data_tuple[0] * brute_force_cmax)

    # grab data for divide and conquer
    divide_and_conquer_data = data[1]
    # divide the time by log_3(size) and add the result to a new list
    for data_tuple in divide_and_conquer_data:
        divide_and_conquer_values_of_cn.append(data_tuple[1]/math.log(data_tuple[0], 3))
    # take the largest value, this is c_max
    divide_and_conquer_cmax = max(divide_and_conquer_values_of_cn)
    for data_tuple in divide_and_conquer_data:
        predicted_divide_and_conquer.append(math.log(data_tuple[0], 3) * divide_and_conquer_cmax)

    # graph results below

    return
