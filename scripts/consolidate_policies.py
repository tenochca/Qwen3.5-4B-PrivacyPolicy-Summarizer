import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import trafilatura
from bs4 import BeautifulSoup
from bs4.filter import Any
from markdownify import markdownify as md
from numpy._typing import NDArray
from numpy.dtypes import StringDType

from qwen3_5_4b_privacypolicy_summarizer.config import (
    APP_350_DIR,
    CONS_POLICY_DATA,
    OPP_115_DIR,
)


def process_html(data_path: Path | str = APP_350_DIR) -> NDArray[Any]:
    "extracts policies from data to plain text"

    policies = []
    tags_to_keep = ["h1", "h2", "h3", "h4", "h5", "h6", "p"]
    for i, path in enumerate(Path(data_path).iterdir()):
        if path.is_file():
            with open(path, 'r', encoding="latin-1") as file:
                soup = BeautifulSoup(file.read(), "html.parser")
                elements = soup.find_all(tags_to_keep)
                if elements != []:
                    combined_text = " ".join(element.get_text(strip=True, separator=" ") for element in elements).strip().replace("\n", "").encode("ascii", "ignore").decode("ascii")
                    policies.append(combined_text)
                else:
                    print(f"Policy unable to be extracted, index: {i}")

    return np.array(policies, dtype=StringDType)

def html_to_markdown(data_path: Path):
    "Extracts policies from HTML and converts them to Markdown"

    policies = []
    for i, path in enumerate(Path(data_path).iterdir()):
        if path.is_file():
            with open(path, 'r', encoding="latin-1") as file:
                cleaned_html = trafilatura.extract(
                    file.read(),
                    output_format="html",
                    include_formatting=True,
                    include_links=True,
                    include_tables=True,
                    include_comments=False,
                    favor_recall=True,
                )

                if not cleaned_html:
                    print(f"{file.name} was unable to be cleaned, index: {i}")


                markdown_text = md(
                    str(cleaned_html),
                    heading_style="ATX",
                    bullets="-",
                    strip=["img", "svg"]
                )

                policy = re.sub(r"\n{3,}", "\n\n", markdown_text).strip().encode("ascii", "ignore").decode("ascii")
                policies.append(policy)

    return np.array(policies, dtype=StringDType)


def main():
    """
    opp_115_policies = html_to_markdown(OPP_115_DIR)
    app_350_policies = html_to_markdown(APP_350_DIR)
    consolidated_policies = np.concatenate((app_350_policies, opp_115_policies))
    print("Size: ", consolidated_policies.size)
    print("Shape: ", consolidated_policies.shape)
    consolidated_policies = pd.Series(consolidated_policies)
    consolidated_policies.to_csv(CONS_POLICY_DATA, header=False)
    #np.savetxt(CONS_POLICY_DATA, consolidated_policies, fmt="%s", encoding="utf-8")

"""
    opp_test = process_html(OPP_115_DIR)
    app_test = process_html(APP_350_DIR)
    test_merged = np.concatenate((opp_test, app_test))
    print(test_merged.size)
    print(test_merged.shape)


if __name__ == "__main__":
    sys.exit(main())
