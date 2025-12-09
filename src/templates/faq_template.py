from typing import List, Dict


def faq_page_template(items: List[Dict]) -> Dict:
    return {
        "page_type": "faq",
        "version": "1.0",
        "items": items
    }
