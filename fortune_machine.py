
# Imani Ashmore
# November 11, 2026
# This program runs a Fortune Telling Machine using imported functions.


import random

#########################################
#               YOUR JOB:               #
#########################################

# Display welcome message
print("=======================================")
print("Welcome to the Fortune Telling Machine!")
print("=======================================")

# Create a list to store fortunes
fortunes = []

print("\n\nEnter some fortunes. Type \"DONE\" when you are through.")

# Get fortunes from the user
fortune = input("Enter a fortune: ")

while fortune != "DONE":
    fortunes.append(fortune)
    fortune = input("Enter a fortune: ")

# Display a random fortune
print()
print(random.choice(fortunes))

# Keep displaying fortunes until the user says no
answer = input("\nAnother fortune (y/n)? ")

while answer == "y":
    print(random.choice(fortunes))
    answer = input("\nAnother fortune (y/n)? ")

# Thank the user
print("\n\nThank you for using the Fortune Telling Machine!")
print("Smash that LIKE and Subscribe button and tell your friends!")
