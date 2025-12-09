import json
from pathlib import Path
from src.models.product_model import Product


class ParsingAgent:
    """
    Responsibility:
    - Read product_data.json
    - Convert to internal Product model
    """

    def __init__(self, data_path: str = "data/product_data.json"):
        self.data_path = Path(data_path)

    def run(self) -> Product:
        with self.data_path.open("r", encoding="utf-8") as f:
            raw = json.load(f)

        return Product(
            name=raw["product_name"],
            concentration=raw["concentration"],
            skin_type=raw["skin_type"],
            key_ingredients=raw["key_ingredients"],
            benefits=raw["benefits"],
            how_to_use=raw["how_to_use"],
            side_effects=raw["side_effects"],
            price=raw["price"],
        )
