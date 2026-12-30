import pandas as pd
import sys
from qwen3_5_4b_privacypolicy_summarizer.config import DISTILLED_SUM_DATA, CONS_POLICY_DATA, DATA_DIR


def main():
    summary_data = pd.read_csv(DISTILLED_SUM_DATA, header=None).iloc[:, 1]
    policy_data = pd.read_csv(CONS_POLICY_DATA, header=None)

    print(summary_data.shape)
    print(policy_data.shape)

    combined = pd.concat([policy_data, summary_data], axis=1, ignore_index=True)
    print(combined.iloc[:, 0].head)
    print(combined.iloc[:, 1].head)
    print(combined.iloc[:, 2])
    print(combined.shape)
    #combined.to_csv(DATA_DIR / "final" / "fine_tuning_data.csv", header=None, index=False)

    

if __name__ == "__main__":
    sys.exit(main())