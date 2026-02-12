import pandas as pd

def clean_survey(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["modalidad"] = df["modalidad"].replace({
        "remtoo": "remoto",
        "presensial": "presencial"
    })

    df["horas_trabajadas"] = df["horas_trabajadas"].clip(lower=20, upper=70)
    df["salario"] = df["salario"].fillna(df["salario"].median())
    df["productividad"] = df["productividad"].fillna(df["productividad"].median())

    return df
