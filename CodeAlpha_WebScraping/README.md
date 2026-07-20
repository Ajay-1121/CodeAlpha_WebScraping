# CodeAlpha_WebScraping

A web scraping project built for the **CodeAlpha Data Analytics Internship** (Task 1). This guide assumes **zero prior coding experience** — every step is spelled out.

---

## What is "web scraping"? (in plain words)

Every website is built out of HTML — the underlying code that tells your browser what to display: this text goes here, this price goes there, in this font, in this color. **Web scraping** just means writing a small program that reads that underlying HTML directly (instead of a human reading the visible page) and automatically copies out the specific pieces of information you want — like a book's title and price — into a spreadsheet.

This project scrapes **[books.toscrape.com](http://books.toscrape.com)**, a website that was built specifically so people can practice scraping on it. Nothing here is illegal or against any rules — this site exists for exactly this purpose.

## What this project does

1. Visits 5 pages of the book listing site
2. For every book on those pages, reads out:
   - Title
   - Price (in £)
   - Whether it's in stock
   - Star rating (1–5)
   - A link to that book's own page
3. Saves all of it into one file: **`books_dataset.csv`**, which opens directly in Excel or Google Sheets like a normal spreadsheet

## What's in this folder

```
CodeAlpha_WebScraping/
├── scraper.py           # the actual scraping program
├── requirements.txt     # list of tools the program needs
├── sample_output.csv    # a small preview of what the output looks like
└── README.md            # this file
```

`books_dataset.csv` is **not** included — it gets created automatically the first time you run the script.

---

## How to run it — step by step

### 1. Install Python (skip if you already have it)

Go to [python.org/downloads](https://www.python.org/downloads/) and install the latest version.
**Important (Windows only):** during installation, tick the box that says **"Add Python to PATH"** before clicking Install.

To check it worked, open a terminal (Command Prompt on Windows, Terminal on Mac) and type:
```bash
python --version
```
You should see something like `Python 3.12.x`.

### 2. Download this project

Either clone it with Git:
```bash
git clone https://github.com/<your-username>/CodeAlpha_WebScraping.git
cd CodeAlpha_WebScraping
```
Or just download the ZIP from GitHub and unzip it, then open a terminal inside that folder.

### 3. Install the tools the script needs

This project needs two extra Python libraries: **requests** (for downloading webpages) and **beautifulsoup4** (for reading HTML). Install both in one go:
```bash
pip install -r requirements.txt
```

### 4. Run the scraper

```bash
python scraper.py
```

You'll see progress messages like:
```
Scraping page 1 of 5...
Scraping page 2 of 5...
...
Done! Saved 100 books to 'books_dataset.csv'.
```

### 5. Open the result

A new file called **`books_dataset.csv`** will appear in the same folder. Double-click it, or open it from Excel/Google Sheets — it's a normal spreadsheet with one row per book.

---

## Want to scrape more (or fewer) pages?

Open `scraper.py` in any text editor, find this line near the top:
```python
NUM_PAGES = 5
```
Change `5` to any number up to `50` (that's how many pages the site has), save the file, and run it again.

## Why is there a `time.sleep(1)` in the code?

That line makes the script pause for 1 second between each page it visits. It's considered good practice ("being polite") not to hit a website with rapid-fire requests — it reduces load on their server and avoids getting your IP temporarily blocked.

## A note on ethics (worth mentioning if asked about this project)

Web scraping real, commercial websites without permission can violate their Terms of Service, so always:
- Check a site's `robots.txt` file (e.g. `example.com/robots.txt`) to see what it allows
- Prefer official APIs when a site offers one
- Don't scrape personal or sensitive data
- Add delays between requests instead of hammering a server

This project deliberately uses books.toscrape.com because it's explicitly built for scraping practice, so none of those concerns apply here — but it's worth understanding for any real-world scraping.
