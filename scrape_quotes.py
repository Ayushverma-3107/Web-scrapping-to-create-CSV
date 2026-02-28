from bs4 import BeautifulSoup as bs
import requests
import csv

# Initialize empty lists and dictionary
author = []
dict_authors = {}

# Loop through the pages (1 to 10) to scrape the data
for k in range(1, 11):
    if k == 1:
        response = requests.get('http://quotes.toscrape.com/')
    else:
        response = requests.get('http://quotes.toscrape.com/' + '/page/' + str(k) + '/')
    data = bs(response.text, 'html.parser')

    # Find all elements with class 'author'
    lst = data.find_all(class_='author')
    
    # Extract author names and update the dictionary count
    for j in lst:
        author_name = j.string.strip()
        author.append(author_name)
        dict_authors[author_name] = dict_authors.get(author_name, 0) + 1

# Define the CSV file path
csv_file_path = 'quotes_authors.csv'

# Write the data into the CSV file
with open(csv_file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Authors Name"])  # Write header row
    writer.writerows([[author_name] for author_name in author])

print("CSV file created successfully!")

# Optionally print the dictionary with quote counts for each author
print("\nQuote counts per author:")
for author_name, count in dict_authors.items():
    print(f"{author_name}: {count}")

