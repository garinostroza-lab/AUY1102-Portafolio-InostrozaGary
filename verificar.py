# -*- coding: utf-8 -*-
"""Revisa que el portafolio tenga todas las piezas que pide la pauta."""
import csv
import glob
import os
import sys

from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
CARPETAS = [
    "01-evaluacion-2",
    "02-evaluacion-3",
    "03-pipeline-github-actions",
    "04-metricas-dora",
    "05-seguridad",
]

fallas = []


def revisar(carpeta):
    ruta = os.path.join(BASE, carpeta)
    if not os.path.isdir(ruta):
        fallas.append(f"falta la carpeta {carpeta}")
        return

    if not os.path.exists(os.path.join(ruta, "README.md")):
        fallas.append(f"{carpeta}: falta README.md")

    comics = glob.glob(os.path.join(ruta, "comic", "*.png"))
    if not comics:
        fallas.append(f"{carpeta}: falta el cómic en comic/")
    for comic in comics:
        try:
            with Image.open(comic) as img:
                if img.width < 1000:
                    fallas.append(f"{carpeta}: el cómic es muy angosto ({img.width}px)")
        except Exception as error:
            fallas.append(f"{carpeta}: no se pudo leer {os.path.basename(comic)} ({error})")

    evidencias = [
        f for f in glob.glob(os.path.join(ruta, "evidencias", "*"))
        if os.path.isfile(f) and not f.endswith(".pyc")
    ]
    if len(evidencias) < 2:
        fallas.append(f"{carpeta}: se esperaban al menos 2 evidencias, hay {len(evidencias)}")


def revisar_dora():
    ruta = os.path.join(BASE, "04-metricas-dora", "despliegues.csv")
    if not os.path.exists(ruta):
        fallas.append("04-metricas-dora: falta despliegues.csv")
        return
    with open(ruta, encoding="utf-8") as fh:
        filas = list(csv.DictReader(fh))
    if len(filas) < 2:
        fallas.append("04-metricas-dora: el CSV debería tener al menos dos publicaciones")
    columnas = {"run_id", "sha", "commit_at", "deployed_at", "resultado", "lead_min"}
    if filas and not columnas.issubset(filas[0].keys()):
        fallas.append("04-metricas-dora: al CSV le faltan columnas")


def main():
    for carpeta in CARPETAS:
        revisar(carpeta)
    revisar_dora()

    print("Revisión del portafolio")
    print("-" * 40)
    for carpeta in CARPETAS:
        estado = "ok" if not any(f.startswith(carpeta) for f in fallas) else "revisar"
        print(f"  {carpeta:<32} {estado}")

    if fallas:
        print("\nProblemas encontrados:")
        for falla in fallas:
            print("  -", falla)
        return 1

    print("\nTodo en orden: 5 prácticas con README, cómic y evidencias.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
