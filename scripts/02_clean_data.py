import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import pandas as pd
from src.clean import clean_survey

# URL del dataset RAW en Zenodo
url = "https://zenodo.org/records/18843311/files/encuesta_teletrabajo_raw.csv?download=1"

df = pd.read_csv(url)
df_clean = clean_survey(df)

df_clean.to_csv("data/processed/encuesta_teletrabajo_clean.csv", index=False)

print("OK: datos descargados desde Zenodo y guardados en data/processed/")