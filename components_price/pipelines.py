# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

from components_price.data.conection import SqlAlchemyConnection


class ComponentsPricePipeline:
    def __init__(self):
        self.connection = SqlAlchemyConnection()

    def process_item(self, item, spider):        
        adapter = ItemAdapter(item)
        with self.connection as sesion:
            sesion.execute_sp("sp_UpsertProductoTiendaYHistorial", {
                "Nombre": adapter.get("name"),
                "Descripcion": adapter.get("url"),
                "NombreTienda": adapter.get("store_name"),
                "SKU": adapter.get("sku"),
                "Precio": adapter.get("price"),
                "Stock": adapter.get("stock"),
                "CodigoMoneda": "MXN"
            })
        return item
