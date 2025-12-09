from typing import Dict
from src.models.product_model import Product


def get_fictional_product_b() -> Dict:
    """
    Fictional structured Product B (allowed by assignment).
    """
    return {
        "name": "RadianceGuard Vitamin C Serum",
        "concentration": "15% Vitamin C",
        "skin_type": ["Normal", "Combination"],
        "key_ingredients": ["Vitamin C", "Niacinamide"],
        "benefits": ["Brightening", "Evens skin tone"],
        "how_to_use": "Apply 2–3 drops at night on clean skin",
        "side_effects": "Mild dryness for some users",
        "price": "₹899"
    }


def compare_products(product_a: Product, product_b: Dict) -> Dict:
    return {
        "products": {
            "product_a": {
                "name": product_a.name,
                "concentration": product_a.concentration,
                "skin_type": product_a.skin_type,
                "key_ingredients": product_a.key_ingredients,
                "benefits": product_a.benefits,
                "how_to_use": product_a.how_to_use,
                "side_effects": product_a.side_effects,
                "price": product_a.price,
            },
            "product_b": product_b,
        },
        "comparisons": {
            "concentration": {
                "product_a": product_a.concentration,
                "product_b": product_b["concentration"],
            },
            "price": {
                "product_a": product_a.price,
                "product_b": product_b["price"],
            },
            "skin_type": {
                "product_a": product_a.skin_type,
                "product_b": product_b["skin_type"],
            },
            "benefits": {
                "product_a": product_a.benefits,
                "product_b": product_b["benefits"],
            },
            "key_ingredients": {
                "product_a": product_a.key_ingredients,
                "product_b": product_b["key_ingredients"],
            },
        },
    }
