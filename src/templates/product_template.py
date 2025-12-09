from typing import Dict


def product_page_template(product_data: Dict) -> Dict:
    return {
        "page_type": "product_description",
        "version": "1.0",
        "product": product_data
    }
