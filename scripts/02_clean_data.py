import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import pandas as pd
from src.clean import clean_survey

df = pd.read_csv("data/raw/encuesta_teletrabajo_raw.csv")
df_clean = clean_survey(df)

df_clean.to_csv("data/processed/encuesta_teletrabajo_clean.csv", index=False)
print("OK: datos limpios guardados en data/processed/encuesta_teletrabajo_clean.csv")
