import scrapy
from scrapy_quotes.items import ScrapyQuotesItem

class QuotesScrapeSpider(scrapy.Spider):
    name = "quotes_scrape"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        quotes = response.css("div.quote")
        for quote in quotes:
            item = ScrapyQuotesItem()
            item['quotes'] = quote.css("span.text::text").get()
            item['author'] = quote.css("small.author::text").get()
            yield item
