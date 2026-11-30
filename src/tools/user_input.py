# FAKE COIN PROBLEM
# AUTHORS: Giorgio Miguel Torregrosa and Justin Gamboa

# Function in charge of getting user input.
def get_user_input():
    # Ensure the user can only create a pile of 3 or more coins.
    while True:
        number_of_coins = int(input("Enter the amount of coins: "))
        if number_of_coins >= 3:
            break
        print("Number of coins must be no less than 3.")
    return number_of_coins
