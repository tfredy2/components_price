# Define here the models for your scraped items
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


# define the fields for your item here like:
class ComponentsPriceItem(scrapy.Item):
    sku = scrapy.Field()
    name = scrapy.Field()
    price = scrapy.Field()
    url = scrapy.Field()
    stock = scrapy.Field()
    envio = scrapy.Field()
    store_name = scrapy.Field()
