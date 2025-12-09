from typing import Dict, List
from src.models.product_model import Product


def answer_question(question: str, product: Product) -> str:
    """
    Simple rule-based answers using only the given product data.
    No external facts or advice added.
    """
    q_lower = question.lower()
    name_lower = product.name.lower()

    if "what is" in q_lower and name_lower in q_lower:
        return (
            f"{product.name} is a serum with {product.concentration} "
            f"for {', '.join(product.skin_type)} skin types. "
            f"It focuses on {', '.join(product.benefits).lower()}."
        )

    if "key ingredients" in q_lower:
        return f"The key ingredients in {product.name} are {', '.join(product.key_ingredients)}."

    if "skin type" in q_lower or "skin types" in q_lower:
        return f"{product.name} is suitable for {', '.join(product.skin_type)} skin types."

    if "concentration" in q_lower:
        return f"{product.name} has a concentration of {product.concentration}."

    if "how should i use" in q_lower or ("how" in q_lower and "use" in q_lower):
        return product.how_to_use

    if "side effects" in q_lower:
        return f"Side effects can include: {product.side_effects}."

    if "sensitive skin" in q_lower:
        return f"For sensitive skin, the product information mentions: {product.side_effects}."

    if "dark spots" in q_lower:
        return f"{product.name} offers benefits such as {', '.join(product.benefits).lower()}."

    if "price" in q_lower:
        return f"The price of {product.name} is {product.price}."

    if "tingling" in q_lower:
        return f"The product data mentions: {product.side_effects}."

    # generic fallback using only the structured fields
    return (
        f"{product.name} contains {product.concentration} with key ingredients "
        f"{', '.join(product.key_ingredients)}, suitable for {', '.join(product.skin_type)} "
        f"skin types and offers benefits such as {', '.join(product.benefits).lower()}."
    )


def build_faq_items(categorized_questions: Dict[str, List[str]], product: Product) -> List[Dict]:
    items = []
    for category, questions in categorized_questions.items():
        for q in questions:
            items.append(
                {
                    "category": category,
                    "question": q,
                    "answer": answer_question(q, product),
                }
            )
    return items
