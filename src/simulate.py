import numpy as np
import pandas as pd

def simulate_survey(n=500, seed=42):
    np.random.seed(seed)

    df = pd.DataFrame({
        "id_empleado": np.arange(1, n + 1),
        "modalidad": np.random.choice(["remoto", "hibrido", "presencial"], size=n, p=[0.4, 0.35, 0.25]),
        "horas_trabajadas": np.random.normal(45, 6, size=n).round(1),
        "salario": np.random.normal(3500000, 900000, size=n).round(0),
        "antiguedad_meses": np.random.randint(1, 120, size=n),
    })

    df["productividad"] = (
        6
        + (df["modalidad"] == "remoto") * 0.7
        + (df["modalidad"] == "hibrido") * 0.3
        - (df["horas_trabajadas"] - 45) * 0.05
        + np.random.normal(0, 1.2, size=n)
    ).round(1)

    df["estres"] = (
        6
        - (df["modalidad"] == "remoto") * 0.6
        - (df["modalidad"] == "hibrido") * 0.2
        + (df["horas_trabajadas"] - 45) * 0.06
        + np.random.normal(0, 1.1, size=n)
    ).round(1)

    # Problemas típicos de raw data
    df.loc[np.random.choice(df.index, size=25, replace=False), "salario"] = np.nan
    df.loc[np.random.choice(df.index, size=20, replace=False), "productividad"] = np.nan
    df.loc[np.random.choice(df.index, size=15, replace=False), "modalidad"] = "remtoo"
    df.loc[np.random.choice(df.index, size=10, replace=False), "modalidad"] = "presensial"
    df.loc[np.random.choice(df.index, size=5, replace=False), "horas_trabajadas"] = 90

    return df
