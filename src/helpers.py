import pandas as pd

def profile(df): 
    table = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "pct_missing": (df.isnull().mean() * 100).round(1),
        "n_unique": df.nunique(),
        "example": df.iloc[0],
    })
    return table.sort_values(by="pct_missing", ascending=False)