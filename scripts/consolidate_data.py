import sys
from pathlib import Path

import numpy as np
import pandas as pd
from numpy.dtypes import StringDType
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
                if elements != []:
                    combined_text = " ".join(element.get_text(strip=True, separator=" ") for element in elements).strip().replace("\n", "").encode("ascii", "ignore").decode("ascii")
                    policies.append(combined_text)
                else:
                    pass

    return np.array(policies, dtype=StringDType)

def main():
    opp_115_policies = process_html(OPP_115_DIR)
    app_350_policies = process_html(APP_350_DIR)
    consolidated_policies = np.concatenate((app_350_policies, opp_115_policies))
    print("Size: ", consolidated_policies.size)
    print("Shape: ", consolidated_policies.shape)
    consolidated_policies = pd.Series(consolidated_policies)
    print(consolidated_policies.isna().sum())
    print(consolidated_policies.iloc[268])
    consolidated_policies.to_csv(CONS_POLICY_DATA, header=False)
    #np.savetxt(CONS_POLICY_DATA, consolidated_policies, fmt="%s", encoding="utf-8")




if __name__ == "__main__":
    sys.exit(main())
