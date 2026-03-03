# Proyecto: Teletrabajo, productividad y estrés (simulación)

Este repositorio implementa un flujo de trabajo reproducible de investigación:

1) Simulación de datos sintéticos (raw)
2) Limpieza y procesamiento (processed)
3) Análisis (tabla)
4) Visualización (figura)

---

## Repositorio de Datos (Zenodo)

El dataset crudo utilizado en este proyecto se encuentra archivado en Zenodo y cuenta con un identificador persistente (DOI):

https://zenodo.org/records/18843311

El script `scripts/02_clean_data.py` descarga automáticamente el dataset desde este repositorio mediante su enlace permanente. Esto garantiza que cualquier persona que clone el repositorio pueda ejecutar el flujo de trabajo completo sin depender de archivos almacenados localmente.

Este enfoque fortalece la reproducibilidad, ya que asegura el uso de una versión fija y archivada del dataset.

---

## Estructura

- data/raw: datos originales archivados en Zenodo
- data/processed: datos limpios generados automáticamente
- src: funciones modulares reutilizables
- scripts: scripts ejecutables (simulación, limpieza, análisis, visualización)
- results/figures: gráficos
- results/tables: tablas

---

## Entorno computacional

- Sistema operativo: Windows
- Shell: PowerShell
- Python: 3.11 (ver environment.yml)
- Dependencias principales: numpy, pandas, matplotlib

---

## Ejecución

1. Activar el entorno:

conda activate simulation_env

2. Ejecutar todo el pipeline:

.\runall.ps1

El pipeline descargará automáticamente el dataset desde Zenodo, realizará la limpieza y generará los resultados.



