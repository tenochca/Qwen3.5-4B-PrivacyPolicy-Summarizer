import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
OPP_115_DIR = RAW_DATA_DIR / "opp_115" / "original_policies"
APP_350_DIR = RAW_DATA_DIR / "app_350"/ "original_policies"
CONS_POLICY_DATA = DATA_DIR / "consolidated_policies" / "policies.csv"
DISTILLED_SUM_DATA = DATA_DIR / "reference_summaries" / "distilled_summaries.csv"
