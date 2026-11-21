"""Project 1C: Web Scraping Books to Scrape

Course: Scripting, Automation, and IoT
Description: Scrapes multiple pages across specified categories on books.toscrape.com, 
computes total category value, average book price, average star ratings, 
and generates an ASCII text histogram of star ratings.
"""

from urllib.parse import urljoin
from bs4 import BeautifulSoup
import requests

# Categories specified in the assignment
CATEGORIES = {
    "Default": (
        "https://books.toscrape.com/catalogue/category/books/default_15/index.html"
    ),
    "Food and Drink": "https://books.toscrape.com/catalogue/category/books/food-and-drink_33/index.html",
}

# Mapping string star classes to numerical values
STAR_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_category(start_url):
  """Paginates through a category URL and extracts book prices and star ratings."""
  prices = []
  ratings = []
  url = start_url

  while url:
    res = requests.get(url)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    for book in soup.select("article.product_pod"):
      # Extract and parse price
      price_text = book.select_one("p.price_color").text.strip()
      price = float(price_text.replace("£", ""))
      prices.append(price)

      # Extract star rating from CSS classes
      rating_classes = book.select_one("p.star-rating")["class"]
      rating_word = [c for c in rating_classes if c != "star-rating"][0]
      ratings.append(STAR_MAP[rating_word])

    # Check for pagination 'next' button
    next_btn = soup.select_one("li.next a")
    url = urljoin(url, next_btn["href"]) if next_btn else None

  return prices, ratings


def main():
  results = {}

  for name, url in CATEGORIES.items():
    print(f"Scraping category: {name}...")
    prices, ratings = scrape_category(url)

    total_val = sum(prices)
    avg_price = total_val / len(prices)
    avg_rating = sum(ratings) / len(ratings)

    results[name] = {
        "count": len(prices),
        "total": total_val,
        "avg_price": avg_price,
        "avg_rating": avg_rating,
        "ratings": ratings,
    }

    print(f"-> Found {len(prices)} books.")

  # Print analytical results
  print("\n" + "=" * 40)
  print("BOOK CATEGORY ANALYSIS REPORT")
  print("=" * 40)
  for name, data in results.items():
    print(f"\nCategory: {name}")
    print(f"  Total Value:         £{data['total']:,.2f}")
    print(f"  Average Price:       £{data['avg_price']:,.2f}")
    print(f"  Average Star Rating: {data['avg_rating']:.2f} / 5")

  # Determine category with highest average price
  highest_cat = max(results.items(), key=lambda x: x[1]["avg_price"])
  print(
      f"\n Highest Average Price Category: {highest_cat[0]}"
      f" (£{highest_cat[1]['avg_price']:.2f})"
  )

  # Bonus: Star Rating Histograms
  print("\n" + "=" * 40)
  print("BONUS: STAR RATING HISTOGRAMS")
  print("=" * 40)
  for name, data in results.items():
    print(f"\n{name} Category:")
    for star in range(1, 6):
      count = data["ratings"].count(star)
      bar = "█" * count
      print(f"  {star} Star{'s' if star > 1 else ' '}: {bar} ({count})")


if __name__ == "__main__":
  main()
