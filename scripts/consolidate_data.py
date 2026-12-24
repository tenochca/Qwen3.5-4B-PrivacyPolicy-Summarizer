import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from qwen3_5_4b_privacypolicy_summarizer.config import (
    APP_350_DIR,
    CONS_POLICY_DATA,
    OPP_115_DIR,
)


def process_csv(data_path: Path | str = OPP_115_DIR) -> list[str]:
    "Extracts policies from opp_115 data"

    policies = []
    for path in Path(data_path).iterdir():
        if path.is_file():
            df = pd.read_csv(path, header=None)
            policy = df.iloc[:, 3].astype(str)
            policies.append(policy)

    print(len(policies))

    return policies


def process_html(data_path: Path | str = APP_350_DIR):
    "extracts policies from app_350 data"

    policies = []
    tags_to_keep = ["h1", "h2", "h3", "h4", "h5", "h6", "p"]
    for path in Path(data_path).iterdir():
        if path.is_file():
            with open(path, 'r', encoding="latin-1") as file:
                soup = BeautifulSoup(file.read(), "html.parser")
                elements = soup.find_all(tags_to_keep)
                combined_text = " ".join(element.get_text(strip=True) for element in elements)
                policies.append(combined_text)

    print(len(policies))

def main():
    opp_policies = process_csv()
    app_policies = process_html()

if __name__ == "__main__":
    sys.exit(main())
