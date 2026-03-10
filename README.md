# Scrapy Documentation Crawler

This project implements a documentation crawler inspired by tools like Firecrawl.

It crawls documentation websites recursively, renders JavaScript pages using Playwright, and converts HTML content into structured Markdown files that can be used by LLMs or search systems.

## Features

- Recursive documentation crawling
- JavaScript rendering with Playwright
- HTML → Markdown conversion
- Metadata extraction (title, source URL)
- Clean Markdown output for LLM ingestion
- Automatic link following within documentation pages

## Tech Stack

- Python
- Scrapy
- Playwright
- Markdownify

## Project Structure

crawler/
spiders/docs.py → main crawler logic  
crawl.py → crawler runner  
output_md/ → generated markdown files  

## How it Works

1. The crawler starts from a documentation entry point.
2. It recursively discovers links within the documentation.
3. Each page is rendered with Playwright to support dynamic content.
4. The HTML content is extracted and converted to Markdown.
5. Markdown files are saved with metadata including the source URL.

## Run the crawler

Install dependencies:
