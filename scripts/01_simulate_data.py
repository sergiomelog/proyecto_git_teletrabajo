from src.simulate import simulate_survey

df = simulate_survey(n=500, seed=42)
df.to_csv("data/raw/encuesta_teletrabajo_raw.csv", index=False)

print("OK: datos sintéticos guardados en data/raw/encuesta_teletrabajo_raw.csv")
