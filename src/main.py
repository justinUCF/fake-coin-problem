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
    # deciding which mode to run in
    parser = argparse.ArgumentParser(description="The Fake Coin Problem")
    parser.add_argument("--mode","-m", choices=["simulation", "experiment"], default="simulation", help="Select the mode to run (default: simulation)")
    args = parser.parse_args()

    # run program with selected mode and display a welcome message
    if args.mode == "simulation":
        print("===================================================================================================================\n                                    T H E   F A K E   C O I N   P R O B L E M                        \n===================================================================================================================\n Welcome to the Fake Coin Problem!\n This program identifies a single fake coin among N identical weighted coins using two algorithms:\n Brute Force (Sequential Pairwise Weighing) and Divide & Conquer (Three-Pile Ternary Search).\n Genuine coins weigh 2 grams, while a fake coin weighs either 1 gram (light) or 3 grams (heavy).\n \n You've selected Simulation mode. Enter a starting coin count (minimum 3). Both algorithms will run at \n that count, and each subsequent run increases the count by 2,048 coins. Results are then printed to the screen.\n===================================================================================================================\n                                       GIORGIO TORREGROSA & JUSTIN GAMBOA\n===================================================================================================================")
        run_again = "y"
        while run_again.lower() == "y":
            simulation(get_user_input())
            run_again = input("Would you like to run again? Type (Y/n): ")
        print("Thanks for playing! Ending Program...")
    elif args.mode == "experiment":
        print("===================================================================================================================\n                                    T H E   F A K E   C O I N   P R O B L E M                        \n===================================================================================================================\n Welcome to the Fake Coin Problem!\n This program identifies a single fake coin among N identical weighted coins using two algorithms:\n Brute Force (Sequential Pairwise Weighing) and Divide & Conquer (Three-Pile Ternary Search).\n Genuine coins weigh 2 grams, while a fake coin weighs either 1 gram (light) or 3 grams (heavy).\n \n You've selected Experiment mode. Both algorithms run on a preset range of pile sizes, many times per size.\n When the runs finish, graphs and tables of the results open for analysis. This can take a few seconds.\n===================================================================================================================\n                                       GIORGIO TORREGROSA & JUSTIN GAMBOA\n===================================================================================================================")
        data = experiment()
        graph_results(data)

# control mechanism to execute main
if __name__ == "__main__":
    main()
