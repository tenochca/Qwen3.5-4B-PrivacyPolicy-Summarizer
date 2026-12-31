import pandas as pd
import sys
from qwen3_5_4b_privacypolicy_summarizer.config import DISTILLED_SUM_DATA, CONS_POLICY_DATA, DATA_DIR

ROWS_TO_REMOVE = [5, 9, 26, 30, 46, 83, 89, 90, 102, 114, 118, 141, 168, 170, 173, 175, 180, 183, 198, 201, 222, 229, 251, 256, 281, 284, 301 ,304 ,311,315, 322, 324, 325, 332, 345]

def main():
    s = pd.read_csv(DISTILLED_SUM_DATA, header=None).reset_index(drop=True)
    p = pd.read_csv(CONS_POLICY_DATA, header=None).drop(ROWS_TO_REMOVE).reset_index(drop=True)

    p.iloc[:, 1] = p.iloc[:, 1].str.replace("\n", "")

    print(s.shape)
    print(s.head)

    print(p.shape)
    print(p.head)

    combined = pd.concat((p, s), axis=1, ignore_index=True)
    print(combined.shape)
    print(combined.head)
    combined.to_csv(DATA_DIR / "final" / "fine_tuning_data.csv", header=None, index=False)

    

if __name__ == "__main__":
    sys.exit(main())