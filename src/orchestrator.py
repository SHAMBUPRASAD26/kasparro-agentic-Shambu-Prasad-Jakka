import json
from pathlib import Path

from src.agents.parsing_agent import ParsingAgent
from src.agents.question_agent import QuestionAgent
from src.agents.faq_agent import FAQAgent
from src.agents.product_page_agent import ProductPageAgent
from src.agents.comparison_agent import ComparisonAgent


class Orchestrator:
    """
    Step pipeline:
    1. Parse product data
    2. Generate categorized questions
    3. Build FAQ page
    4. Build Product page
    5. Build Comparison page
    """

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.parsing_agent = ParsingAgent()
        self.question_agent = QuestionAgent()
        self.faq_agent = FAQAgent()
        self.product_page_agent = ProductPageAgent()
        self.comparison_agent = ComparisonAgent()

    def run(self):
        # 1. Parse product data
        product = self.parsing_agent.run()

        # 2. Generate questions
        categorized_questions = self.question_agent.run(product)

        # 3. FAQ Page
        faq_page = self.faq_agent.run(categorized_questions, product)
        self._write_json("faq.json", faq_page)

        # 4. Product Page
        product_page = self.product_page_agent.run(product)
        self._write_json("product_page.json", product_page)

        # 5. Comparison Page
        comparison_page = self.comparison_agent.run(product)
        self._write_json("comparison_page.json", comparison_page)

    def _write_json(self, filename: str, data):
        path = self.output_dir / filename
        with path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
