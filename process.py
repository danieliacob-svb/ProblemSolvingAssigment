"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""




import csv
from collections import defaultdict

def load_data(file_path):
    with open(file_path, mode='r') as file:
        reader = csv.DictReader(file)
        return list(reader)

def filter_reviews_by_park(data, park):
    return [row for row in data if row['Branch'] == park]

def count_reviews_by_location(data, park, location):
    return sum(1 for row in data if row['Branch'] == park and row['Reviewer_Location'] == location)

def average_rating_by_year(data, park, year):
    reviews = [int(row['Rating']) for row in data if row['Branch'] == park and row['Year_Month'].startswith(year)]
    return sum(reviews) / len(reviews) if reviews else 0

def average_score_by_location(data):
    scores = defaultdict(list)
    for row in data:
        scores[(row['Branch'], row['Reviewer_Location'])].append(int(row['Rating']))
    return {key: sum(values) / len(values) for key, values in scores.items()}

