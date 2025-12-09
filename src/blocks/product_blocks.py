from typing import Dict
from src.models.product_model import Product


def build_product_summary(product: Product) -> str:
    return (
        f"{product.name} is a {product.concentration} serum designed for "
        f"{', '.join(product.skin_type)} skin types and provides benefits such as "
        f"{', '.join(product.benefits).lower()}."
    )


def build_product_usage(product: Product) -> str:
    return product.how_to_use


def build_product_safety(product: Product) -> str:
    return f"The product information notes: {product.side_effects}."


def build_product_page_data(product: Product) -> Dict:
    return {
        "name": product.name,
        "price": product.price,
        "concentration": product.concentration,
        "skin_type": product.skin_type,
        "key_ingredients": product.key_ingredients,
        "benefits": product.benefits,
        "summary": build_product_summary(product),
        "how_to_use": build_product_usage(product),
        "safety": build_product_safety(product),
    }
