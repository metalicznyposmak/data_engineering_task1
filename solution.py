import pandas as pd
import re
def add_virtual_column(df: pd.DataFrame, role: str, column_name: str):
    if not re.fullmatch(r"[A-Za-z_]+", column_name): # column_name validation
        return pd.DataFrame([])
    
    if not re.fullmatch(r"[A-Za-z_+\-*: ]+", role): # role validation
        return pd.DataFrame([])

    role_splited = re.split(r"([+\-*:])", role.replace(" ", "")) # Creating a list based on role argument

    cols = role_splited[::2] # Taking only even indexed for validation
    if not all(col in df.columns for col in cols): # Column existance validation
        return pd.DataFrame([])

    first_column = df[role_splited[0]] # Creating a reference for a first column

    df[column_name] = first_column

    for i in range(1, len(role_splited), 2):
        operator = role_splited[i]
        next_column = role_splited[i + 1]

        if operator == "+":
            df[column_name] += df[next_column]
        elif operator == "-":
            df[column_name] -= df[next_column]
        elif operator == "*":
            df[column_name] *= df[next_column]
        elif operator in [":","/"]:
            df[column_name] /= df[next_column]

    return df