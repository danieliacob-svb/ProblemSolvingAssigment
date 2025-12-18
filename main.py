"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""




from tui import display_main_menu, display_submenu_A, display_submenu_B
from process import load_data, filter_reviews_by_park, count_reviews_by_location, average_rating_by_year, average_score_by_location
from visual import plot_reviews_pie_chart, plot_average_review_bar_chart, plot_top_locations_bar_chart, plot_monthly_average_bar_chart


#this is thw main function 
def main():
    data = load_data("data/disneyland_reviews.csv")
    print(f"Dataset loaded successfully with {len(data)} rows.")

    while True:
        choice = display_main_menu()
        if choice == 'A':
            handle_menu_option_A(data)
        elif choice == 'B':
            handle_menu_option_B(data)
        elif choice == 'C':
            print("Export data feature is under development.")
        elif choice == 'Q':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")



#
def handle_menu_option_A(data):
    while True:
        choice = display_submenu_A()
        if choice == '1':
            park = input("Enter park name: ")
            reviews = filter_reviews_by_park(data, park)
            print(f"Reviews for {park}:\n", reviews)
        elif choice == '2':
            park = input("Enter park name: ")
            location = input("Enter location: ")
            count = count_reviews_by_location(data, park, location)
            print(f"Number of reviews for {park} from {location}: {count}")
        elif choice == '3':
            park = input("Enter park name: ")
            year = input("Enter year: ")
            avg_rating = average_rating_by_year(data, park, year)
            print(f"Average rating for {park} in {year}: {avg_rating}")
        elif choice == '4':
            avg_scores = average_score_by_location(data)
            print("Average scores by location:\n", avg_scores)
        elif choice == 'Q':
            break
        else:
            print("Invalid option. Please try again.")

def handle_menu_option_B(data):
    while True:
        choice = display_submenu_B()
        if choice == '1':
            plot_reviews_pie_chart(data)
        elif choice == '2':
            plot_average_review_bar_chart(data)
        elif choice == '3':
            park = input("Enter park name: ")
            plot_top_locations_bar_chart(data, park)
        elif choice == '4':
            park = input("Enter park name: ")
            plot_monthly_average_bar_chart(data, park)
        elif choice == 'Q':
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()


 




