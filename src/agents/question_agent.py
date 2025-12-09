from typing import Dict
from src.models.product_model import Product
from src.blocks.question_blocks import generate_categorized_questions


class QuestionAgent:
    """
    Responsibility:
    - Takes Product
    - Returns categorized questions
    """

    def run(self, product: Product) -> Dict:
        return generate_categorized_questions(product)
