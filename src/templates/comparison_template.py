from typing import Dict


def comparison_page_template(comparison_data: Dict) -> Dict:
    return {
        "page_type": "comparison",
        "version": "1.0",
        "data": comparison_data
    }
