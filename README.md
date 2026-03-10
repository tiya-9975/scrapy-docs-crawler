# Firecrawl-style Documentation Crawler

This project implements a documentation crawler similar to Firecrawl using Scrapy and Playwright.

## Features

- Recursive documentation crawling
- JavaScript rendering with Playwright
- HTML → Markdown conversion
- Metadata + source URL storage
- Structured Markdown output

## Run

Install dependencies:

pip install -r requirements.txt

Run crawler:

python crawl.py https://docs.python.org/3/tutorial/

Output files are stored in:

output_md/