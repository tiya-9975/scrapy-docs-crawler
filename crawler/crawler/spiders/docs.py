import scrapy
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor
from markdownify import markdownify as md
import os


class DocsSpider(CrawlSpider):
    name = "docs"
    allowed_domains = ["docs.python.org"]
    start_urls = ["https://docs.python.org/3/tutorial/index.html"]

    rules = (
        Rule(
            LinkExtractor(allow=r"/3/tutorial/.*\.html"),
            callback="parse_page",
            follow=True,
            process_request="use_playwright"
        ),
    )

    def use_playwright(self, request, response):
        request.meta["playwright"] = True
        return request


    def parse_page(self, response):

        title = response.css("h1::text").get()
        html_content = response.css("div.body").get()

        if html_content:
            markdown_content = md(html_content)

            os.makedirs("output_md", exist_ok=True)

            filename = response.url.split("/")[-1].replace(".html", "") + ".md"
            filepath = os.path.join("output_md", filename)

            from datetime import datetime

        with open(filepath, "w", encoding="utf-8") as f:
         f.write("---\n")
         f.write(f"title: {title}\n")
         f.write(f"url: {response.url}\n")
         f.write("source: python_docs\n")
         f.write(f"crawled_at: {datetime.utcnow().isoformat()}\n")
         f.write("---\n\n")
         f.write(f"# {title}\n\n")
         f.write(markdown_content)