from pathlib import Path

import pandas as pd

from qwen3_5_4b_privacypolicy_summarizer.config import (
    CONS_POLICY_DATA,
    APP_350_DIR,
    OPP_115_DIR,
)


policies = []

for path in Path(OPP_115_DIR).iterdir():
    if path.is_file():
        df = pd.read_csv(path, header=None)
        policy = df.iloc[:, 3].astype(str)
        policies.append(policy)


pd.Series(policies).to_csv(CONS_POLICY_DATA, header=False, index=False)
