# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

# imports
import argparse
from tools.user_input import get_user_input
from runners.simulation import simulation
from runners.experiment import experiment
from tools.graphs import graph_results

# main executable function
def main():
    parser = argparse.ArgumentParser(description="The Fake Coin Problem")
    parser.add_argument("--mode","-m", choices=["simulation", "experiment"], default="simulation", help="Select the mode to run (default: simulation)")
    args = parser.parse_args()

    if args.mode == "simulation":
        run_again = "y"
        while run_again.lower() == "y":
            simulation(get_user_input())
            run_again = input("Would you like to run again? (Y/n) ")
        print("Thanks for playing! Ending Program...")
    elif args.mode == "experiment":
        data = experiment()
        graph_results(data)

# control mechanism to execute main
if __name__ == "__main__":
    main()
