import scrapy

from components_price.helpers.loaders import ComponentsLoader
from components_price.items import ComponentsPriceItem

class MainSpider(scrapy.Spider):
    name = 'components_price_main'

    async def start(self):
        urls = [
            '',
            ]
        
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        for cyber in response.css("div.emproduct_right"):
            loader = ComponentsLoader(item=ComponentsPriceItem(),selector = cyber,  response=response)
            loader.add_value("store_name", "Cyberpuerta")
            loader.add_css("sku", "div.emproduct_right_artnum::text")
            loader.add_css("name", "a.emproduct_right_title::text")
            loader.add_css("price", "label.price::text")
            loader.add_css("stock", "div.emstock span::text")
            loader.add_css("envio", "span.deliveryvalue::text")
            loader.add_css("url", "a.emproduct_right_title::attr(href)")
            yield loader.load_item()

            next_page = response.css("a.next::attr(href)").get()
            if next_page:
                yield response.follow(next_page, self.parse)