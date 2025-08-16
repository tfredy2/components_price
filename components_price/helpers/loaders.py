import re
from scrapy.loader import ItemLoader
from itemloaders.processors import TakeFirst, MapCompose

def clean_text(value: str):
    """Quita saltos de línea, tabs y dobles espacios"""
    return re.sub(r"\s+", " ", value).strip()

def parse_price(value: str):
    """Convierte el precio a float"""
    return float(value.replace("$", "").replace(",", "").strip())

def parse_stock(value: str):
    """Convierte stock a entero, si está vacío devuelve 0"""
    try:
        return int(value.strip())
    except (ValueError, AttributeError):
        return 0
    
def parse_sku(sku:str) -> str:
        return sku.replace("SKU: ","").strip()
    
class ComponentsLoader(ItemLoader):
    default_output_processor = TakeFirst()

    sku_in = MapCompose(clean_text,parse_sku)
    name_in = MapCompose(clean_text)
    url_in = MapCompose(clean_text)
    price_in = MapCompose(clean_text, parse_price)
    stock_in = MapCompose(clean_text, parse_stock)
    envio_in = MapCompose(clean_text,parse_price)
