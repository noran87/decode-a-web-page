import requests
from bs4 import BeautifulSoup

# URL of The New York Times homepage
url = "https://www.nytimes.com/"

# Send an HTTP request to the website
response = requests.get(url)

# Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Find all article titles - NYT uses <h3> and <h2> tags for headlines
titles = soup.find_all(['h2', 'h3'])

print("New York Times - Article Titles:\n")

# Loop through the titles and print them
for title in titles:
    text = title.get_text().strip()
    if text:  # make sure it's not empty
        print("-", text)
