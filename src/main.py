# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

# imports
import argparse
from tools.user_input import get_user_input
from runners.simulation import simulation
from runners.experiment import experiment
from tools.graphs import graph_results, plot_weighings

# main executable function
def main():
    parser = argparse.ArgumentParser(description="The Fake Coin Problem")
    parser.add_argument("--mode","-m", choices=["simulation", "experiment"], default="simulation", help="Select the mode to run (default: simulation)")
    args = parser.parse_args()

    if args.mode == "simulation":
        simulation(get_user_input())
    elif args.mode == "experiment":
        data = experiment()
        graph_results(data)
        plot_weighings(data)

# control mechanism to execute main
if __name__ == "__main__":
    main()
