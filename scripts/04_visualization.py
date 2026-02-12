import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/encuesta_teletrabajo_clean.csv")

plt.figure(figsize=(7, 5))
for modalidad in ["remoto", "hibrido", "presencial"]:
    subset = df[df["modalidad"] == modalidad]
    plt.hist(subset["estres"], bins=15, alpha=0.5, label=modalidad)

plt.title("Distribución de estrés por modalidad")
plt.xlabel("Estrés (1-10)")
plt.ylabel("Frecuencia")
plt.legend()

plt.tight_layout()
plt.savefig("results/figures/estres_por_modalidad.png", dpi=200)
plt.close()

print("OK: figura guardada en results/figures/estres_por_modalidad.png")
