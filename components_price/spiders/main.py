import scrapy

from components_price.items import ComponentsPriceItem

class MainSpider(scrapy.Spider):
    name = 'components_price_main'

    async def start(self):
        urls = [
            'https://www.cyberpuerta.mx/Computo-Hardware/Componentes/Tarjetas-de-Video/'
            ]
        
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        for quote in response.css("div.emproduct_right"):
            item = ComponentsPriceItem()
            item["sku"] = quote.css("div.emproduct_right_artnum::text").get().replace("SKU: ","").strip()
            item["name"] = quote.css("a.emproduct_right_title::text").get(default="").replace("\n","").strip()
            item["price"] = float(quote.css("label.price::text").get().strip().replace("$", "").replace(",", ""))
            item["url"] = quote.css("a.emproduct_right_title::attr(href)").get()
            item["stock"] = int(quote.css("div.emstock span::text").get())
            yield item