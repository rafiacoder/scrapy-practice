import scrapy
class ScrapyQuotesItem(scrapy.Item):
    quotes=scrapy.Field()
    author=scrapy.Field()
