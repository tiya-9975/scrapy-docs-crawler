import sys
import subprocess

if len(sys.argv) < 2:
    print("Usage: python crawl.py <url>")
    sys.exit(1)

url = sys.argv[1]

subprocess.run([
    "scrapy",
    "crawl",
    "docs",
    "-a",
    f"start_url={url}"
])