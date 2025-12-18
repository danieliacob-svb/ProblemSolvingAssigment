"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""


def display_main_menu():
    print("\nMain Menu:")
    print("A. View Data")
    print("B. Visualize Data")
    print("C. Export Data")
    print("X. Quit")
    return input("Choose an option: ").strip().upper()

def display_submenu_A():
    print("\nSubmenu A:")
    print("1. View all reviews for a park")
    print("2. Number of reviews for a park by location")
    print("3. Average rating for a park in a specific year")
    print("4. Average score per park by reviewer location")
    print("Q. Back to Main Menu")
    return input("Choose an option: ").strip().upper()

def display_submenu_B():
    print("\nSubmenu B:")
    print("1. Pie chart of reviews by park")
    print("2. Average review scores by park")
    print("3. Top 10 locations by average rating for a park")
    print("4. Monthly average ratings for a park")
    print("Q. Back to Main Menu")
    return input("Choose an option: ").strip().upper()

