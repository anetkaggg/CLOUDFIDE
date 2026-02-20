import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    role = role.strip()

    if not re.fullmatch(r"[A-Za-z_]+", new_column):
        return pd.DataFrame([])

    match = re.fullmatch(r"([A-Za-z_]+)\s*([\+\-\*])\s*([A-Za-z_]+)", role)
    if not match:
        return pd.DataFrame([])

    col1, operator, col2 = match.groups()

    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame([])

    new_df = df.copy()

    if operator == "+":
        new_df[new_column] = df[col1] + df[col2]
    elif operator == "-":
        new_df[new_column] = df[col1] - df[col2]
    elif operator == "*":
        new_df[new_column] = df[col1] * df[col2]
    else:
        return pd.DataFrame([])

    return new_df