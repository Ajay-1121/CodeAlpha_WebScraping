"""
Web Scraper — CodeAlpha Data Analytics Internship (Task 1)

WHAT THIS SCRIPT DOES, IN PLAIN WORDS:
---------------------------------------
It visits a website (books.toscrape.com — a site made specifically for
people to practice web scraping on, so this is 100% safe and legal to
scrape), reads the book listings on each page, and pulls out:
  - the book's title
  - its price
  - whether it's in stock
  - its star rating (1 to 5)
  - a link to the book's own page

It then saves everything into a single file called "books_dataset.csv",
which you can open in Excel, Google Sheets, or any spreadsheet program.

That's it — no AI, no magic. It just reads the webpage's HTML (the code
that builds the page) and copies out the pieces we care about.
"""

import csv
import time
import requests
from bs4 import BeautifulSoup

# ---------------------------------------------------------------------
# SETTINGS — change these if you want to scrape more/fewer pages
# ---------------------------------------------------------------------
BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = "books_dataset.csv"
NUM_PAGES = 5  # the site has 50 pages total; 5 is enough for a demo

# The website shows star ratings as CSS class names like "One", "Two",
# "Three" instead of numbers. This dictionary converts them to numbers.
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_page(page_number):
    """
    Downloads ONE page of book listings and pulls the useful info out
    of its HTML. Returns a list of dictionaries — one per book.
    """
    url = BASE_URL.format(page_number)
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # stops here if the page failed to load

    # BeautifulSoup turns the raw HTML text into something we can
    # search through easily, like "find me every book listing".
    soup = BeautifulSoup(response.text, "html.parser")

    books = []
    # Every book on the page is wrapped in <article class="product_pod">
    for article in soup.find_all("article", class_="product_pod"):

        # The title is stored in the link's "title" attribute
        title = article.h3.a["title"]

        # The price is inside a <p class="price_color"> tag, e.g. "£51.77"
        price_text = article.find("p", class_="price_color").text
        price = price_text.replace("£", "").strip()

        # Stock status, e.g. "In stock"
        availability = article.find("p", class_="instock availability").text.strip()

        # The star rating is stored as a CSS class, e.g. class="star-rating Three"
        rating_classes = article.find("p", class_="star-rating")["class"]
        rating_word = [c for c in rating_classes if c != "star-rating"][0]
        rating = RATING_WORDS.get(rating_word, "N/A")

        # Build the full link to the book's own page
        relative_link = article.h3.a["href"]
        product_url = "http://books.toscrape.com/catalogue/" + relative_link.replace("../../../", "")

        books.append({
            "title": title,
            "price_gbp": price,
            "availability": availability,
            "rating_out_of_5": rating,
            "product_url": product_url,
        })

    return books


def main():
    all_books = []

    for page in range(1, NUM_PAGES + 1):
        print(f"Scraping page {page} of {NUM_PAGES}...")
        try:
            books = scrape_page(page)
        except requests.exceptions.RequestException as e:
            print(f"Could not load page {page} — stopping here. ({e})")
            break

        if not books:
            # We've run past the last page of results
            break

        all_books.extend(books)

        # Being polite: pause briefly between requests instead of
        # hammering the website with rapid-fire visits.
        time.sleep(1)

    # Save everything to a CSV file (a simple spreadsheet format)
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["title", "price_gbp", "availability", "rating_out_of_5", "product_url"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_books)

    print(f"\nDone! Saved {len(all_books)} books to '{OUTPUT_FILE}'.")
    print("Open that file in Excel or Google Sheets to see the results.")


if __name__ == "__main__":
    main()
