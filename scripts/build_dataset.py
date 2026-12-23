import pandas as pd

def load_data(path) -> pd.DataFrame:
    "Load data into pandas dataframe"
    df = pd.read_csv(path)