import pandas as pd
import re

def clean_text(df, col="text"):
    cleaned = []
    for t in df[col]:
        t = str(t).lower()
        t = re.sub(r"[^a-z0-9\s]", "", t)
        tokens = t.split()
        cleaned.append(tokens)
    df[col + "_cleaned"] = cleaned
    return df

if __name__ == "__main__":
    df = pd.DataFrame({"text": ["Hello World!", "Python @ Dev"]})
    print(clean_text(df))
