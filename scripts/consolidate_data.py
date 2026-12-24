import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from qwen3_5_4b_privacypolicy_summarizer.config import (
    APP_350_DIR,
    CONS_POLICY_DATA,
    OPP_115_DIR,
)


def process_html(data_path: Path | str = APP_350_DIR) -> list[str]:
    "extracts policies from app_350 data"

    policies = []
    tags_to_keep = ["h1", "h2", "h3", "h4", "h5", "h6", "p"]
    for path in Path(data_path).iterdir():
        if path.is_file():
            with open(path, 'r', encoding="latin-1") as file:
                soup = BeautifulSoup(file.read(), "html.parser")
                elements = soup.find_all(tags_to_keep)
                combined_text = " ".join(element.get_text(strip=True, separator=" ") for element in elements)
                policies.append(combined_text)

    return policies

def main():
    opp_115_policies = process_html(OPP_115_DIR)
    app_350_policies = process_html(APP_350_DIR)
    print(opp_115_policies[0])
    print("\n\n")
    print(app_350_policies[0])



if __name__ == "__main__":
    sys.exit(main())
