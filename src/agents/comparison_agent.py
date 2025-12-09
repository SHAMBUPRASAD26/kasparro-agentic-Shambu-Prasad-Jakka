from src.models.product_model import Product
from src.blocks.comparison_blocks import get_fictional_product_b, compare_products
from src.templates.comparison_template import comparison_page_template


class ComparisonAgent:
    """
    Responsibility:
    - Creates Comparison JSON page (GlowBoost vs Product B)
    """

    def run(self, product: Product):
        product_b = get_fictional_product_b()
        comparison_data = compare_products(product, product_b)
        return comparison_page_template(comparison_data)
