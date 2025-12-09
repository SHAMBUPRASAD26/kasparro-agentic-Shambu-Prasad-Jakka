from src.models.product_model import Product
from src.blocks.product_blocks import build_product_page_data
from src.templates.product_template import product_page_template


class ProductPageAgent:
    """
    Responsibility:
    - Creates Product Description JSON page
    """

    def run(self, product: Product):
        data = build_product_page_data(product)
        return product_page_template(data)
