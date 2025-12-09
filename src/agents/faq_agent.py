from typing import Dict
from src.models.product_model import Product
from src.blocks.faq_blocks import build_faq_items
from src.templates.faq_template import faq_page_template


class FAQAgent:
    """
    Responsibility:
    - Creates FAQ JSON page
    """

    def run(self, categorized_questions: Dict, product: Product) -> Dict:
        items = build_faq_items(categorized_questions, product)
        if len(items) < 5:
            raise ValueError("FAQ must contain at least 5 Q&A items.")
        return faq_page_template(items)
