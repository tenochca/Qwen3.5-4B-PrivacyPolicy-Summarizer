import pandas as pd
import numpy as np
from pathlib import Path
from qwen3_5_4b_privacypolicy_summarizer.config import OPP_115_DIR, ISO_DATA_DIR

policies = []

for path in Path(OPP_115_DIR).iterdir():
    if path.is_file():
        df = pd.read_csv(path, header=None)
        policy = df.iloc[:, 3].astype(str)
        policies.append(policy)

pd.Series(policies).to_csv(ISO_DATA_DIR, header=False)


        
