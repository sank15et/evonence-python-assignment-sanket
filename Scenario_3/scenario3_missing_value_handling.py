import pandas as pd

def fix_income(df, col="income", threshold=0.5):
    skew = df[col].dropna().skew()
    if abs(skew) <= threshold:
        fill = df[col].median()
    else:
        fill = df[col].mode()[0]
    df[col] = df[col].fillna(fill)
    return df

if __name__ == "__main__":
    import numpy as np
    df = pd.DataFrame({"income": [10,20,np.nan,30,np.nan]})
    print("Before:\n", df)
    print("\nAfter:\n", fix_income(df))
