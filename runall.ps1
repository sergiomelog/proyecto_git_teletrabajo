Write-Output "== INICIANDO PIPELINE =="

# Crear carpetas si no existen
New-Item -ItemType Directory -Force data\raw | Out-Null
New-Item -ItemType Directory -Force data\processed | Out-Null
New-Item -ItemType Directory -Force results\figures | Out-Null
New-Item -ItemType Directory -Force results\tables | Out-Null

Write-Output "Paso 1: Simulación"
python scripts\01_simulate_data.py

Write-Output "Paso 2: Limpieza"
python scripts\02_clean_data.py

Write-Output "Paso 3: Análisis (tabla)"
python scripts\03_analysis.py

Write-Output "Paso 4: Visualización (figura)"
python scripts\04_visualization.py

Write-Output "== PIPELINE TERMINADO =="
