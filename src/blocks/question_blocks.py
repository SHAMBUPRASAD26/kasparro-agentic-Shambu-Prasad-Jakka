from typing import List, Dict
from src.models.product_model import Product


def generate_informational_questions(product: Product) -> List[str]:
    return [
        f"What is {product.name}?",
        f"What are the key ingredients in {product.name}?",
        f"What skin types is {product.name} suitable for?",
        f"What is the concentration of Vitamin C in {product.name}?"
    ]


def generate_usage_questions(product: Product) -> List[str]:
    return [
        f"How should I use {product.name}?",
        f"Can I use {product.name} in the morning?",
        f"Can I use sunscreen after applying {product.name}?"
    ]


def generate_safety_questions(product: Product) -> List[str]:
    return [
        f"Are there any side effects of using {product.name}?",
        f"Is {product.name} suitable for sensitive skin?",
        f"What should I do if I feel tingling after using {product.name}?"
    ]


def generate_purchase_questions(product: Product) -> List[str]:
    return [
        f"What is the price of {product.name}?",
        f"Is {product.name} affordable compared to similar serums?"
    ]


def generate_comparison_questions(product: Product) -> List[str]:
    return [
        f"How does {product.name} compare to another Vitamin C serum?",
        f"Does {product.name} offer similar benefits to other Vitamin C serums?"
    ]


def generate_categorized_questions(product: Product) -> Dict[str, List[str]]:
    """
    Returns at least 15 categorized questions.
    """
    categories = {
        "informational": generate_informational_questions(product),
        "usage": generate_usage_questions(product),
        "safety": generate_safety_questions(product),
        "purchase": generate_purchase_questions(product),
        "comparison": generate_comparison_questions(product),
    }

    # Ensure we exceed 15 questions
    extra = [
        f"Can {product.name} help with dark spots?",
        f"How long should I continue using {product.name} to see its benefits?"
    ]
    categories["additional"] = extra

    return categories
