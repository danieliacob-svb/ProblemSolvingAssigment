"""
This module is responsible for visualising the data using Matplotlib.
Any visualisations should be generated via functions in this module.
"""



import matplotlib.pyplot as plt
from collections import Counter
from process import filter_reviews_by_park

def plot_reviews_pie_chart(data):
    counts = Counter(row['Branch'] for row in data)
    plt.pie(counts.values(), labels=counts.keys(), autopct='%1.1f%%')
    plt.title("Reviews by Park")
    plt.show()

def plot_average_review_bar_chart(data):
    counts = Counter(row['Branch'] for row in data)
    scores = {branch: sum(int(row['Rating']) for row in data if row['Branch'] == branch) / count 
              for branch, count in counts.items()}
    plt.bar(scores.keys(), scores.values())
    plt.title("Average Review Scores by Park")
    plt.ylabel("Average Rating")
    plt.show()

def plot_top_locations_bar_chart(data, park):
    reviews = filter_reviews_by_park(data, park)
    locations = Counter(row['Reviewer_Location'] for row in reviews)
    sorted_locations = sorted(locations.items(), key=lambda x: -x[1])[:10]
    plt.bar([loc[0] for loc in sorted_locations], [loc[1] for loc in sorted_locations])
    plt.title(f"Top 10 Locations for {park}")
    plt.ylabel("Number of Reviews")
    plt.show()

def plot_monthly_average_bar_chart(data, park):
    reviews = filter_reviews_by_park(data, park)
    monthly_scores = defaultdict(list)
    for row in reviews:
        month = row['Year_Month'].split('-')[1]
        monthly_scores[month].append(int(row['Rating']))
    averages = {month: sum(scores) / len(scores) for month, scores in monthly_scores.items()}
    months = sorted(averages.keys(), key=lambda m: int(m))
    plt.bar(months, [averages[m] for m in months])
    plt.title(f"Monthly Average Ratings for {park}")
    plt.ylabel("Average Rating")
    plt.show()
