import pandas as pd

df = pd.read_csv("data/processed/encuesta_teletrabajo_clean.csv")

summary = (
    df.groupby("modalidad")[["productividad", "estres", "horas_trabajadas", "salario"]]
    .mean()
    .round(2)
)

summary.to_csv("results/tables/tabla_promedios_por_modalidad.csv")
print("OK: tabla guardada en results/tables/tabla_promedios_por_modalidad.csv")
