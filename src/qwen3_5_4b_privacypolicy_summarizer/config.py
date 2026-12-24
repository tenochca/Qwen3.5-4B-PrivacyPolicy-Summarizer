import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
OPP_115_DIR = DATA_DIR / "opp-115" / "pretty_print"
ISO_DATA_DIR = DATA_DIR / "isolated_policies"
