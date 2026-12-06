# -*- coding: utf-8 -*-
"""Genera la tabla y el gráfico de las métricas DORA a partir de despliegues.csv."""
import csv
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AZUL = (0, 90, 170)
GRIS = (90, 98, 110)
VERDE = (35, 140, 80)
ROJO = (190, 60, 60)
FONDO = (250, 251, 253)


def f(size, bold=False):
    ruta = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(ruta, size)


def tabla_dora():
    ruta = os.path.join(BASE, "despliegues.csv")
    if not os.path.exists(ruta):
        ruta = os.path.join(os.path.dirname(BASE), "despliegues.csv")
    filas = list(csv.DictReader(open(ruta, encoding="utf-8")))
    despliegues = [r for r in filas if r["resultado"] == "success" and "push main" in r["evento"]]
    fallas = [r for r in filas if r["resultado"] == "failure"]
    lead = [float(r["lead_min"]) for r in despliegues]

    datos = [
        ("Frecuencia de despliegue", f"{len(despliegues)} publicaciones en 1 dia", "2 por dia"),
        ("Lead time", f"{lead[0]:.2f} y {lead[1]:.2f} min", f"{sum(lead)/len(lead):.2f} min promedio"),
        ("Tasa de falla de cambios", f"{len(fallas)} de {len(filas)} ejecuciones", f"{100*len(fallas)/len(filas):.0f} %"),
        ("Tiempo de recuperacion", "de 00:52 a 01:27 UTC", "34,5 min"),
    ]

    ancho, alto = 1240, 470
    img = Image.new("RGB", (ancho, alto), FONDO)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, ancho, 66], fill=AZUL)
    d.text((28, 18), "Métricas DORA del pipeline", font=f(30, True), fill="white")

    y = 92
    d.text((28, y), "Métrica", font=f(20, True), fill=AZUL)
    d.text((470, y), "Dato medido", font=f(20, True), fill=AZUL)
    d.text((930, y), "Resultado", font=f(20, True), fill=AZUL)
    d.line([(28, y + 32), (ancho - 28, y + 32)], fill=(210, 216, 224), width=2)
    y += 50
    for nombre, dato, resultado in datos:
        d.text((28, y), nombre, font=f(21), fill=GRIS)
        d.text((470, y), dato, font=f(21), fill=(40, 46, 56))
        d.text((930, y), resultado, font=f(22, True), fill=AZUL)
        y += 52
    d.line([(28, y + 6), (ancho - 28, y + 6)], fill=(210, 216, 224), width=2)
    d.text((28, y + 24), "Ventana: 28-11-2026, 00:00 a 24:00 UTC", font=f(18), fill=GRIS)
    img.save(os.path.join(BASE, "tabla_dora.png"))
    return lead


def grafico(lead):
    ancho, alto = 1240, 520
    img = Image.new("RGB", (ancho, alto), FONDO)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, ancho, 66], fill=AZUL)
    d.text((28, 18), "Lead time por publicación", font=f(30, True), fill="white")

    base_y = 440
    alto_max = 300
    maximo = max(lead) if lead else 1
    for i, valor in enumerate(lead):
        x = 180 + i * 340
        altura = int(alto_max * valor / maximo)
        d.rectangle([x, base_y - altura, x + 170, base_y], fill=VERDE if valor < 5 else ROJO)
        d.text((x + 10, base_y - altura - 40), f"{valor:.2f} min", font=f(24, True), fill=GRIS)
        d.text((x + 40, base_y + 14), f"D{i+1}", font=f(24, True), fill=AZUL)
    d.line([(120, base_y), (ancho - 60, base_y)], fill=(90, 98, 110), width=3)
    d.text((180, base_y + 60), "Promedio: %.2f min" % (sum(lead) / len(lead)), font=f(24, True), fill=AZUL)
    img.save(os.path.join(BASE, "grafico_lead_time.png"))


if __name__ == "__main__":
    grafico(tabla_dora())
    print("imagenes DORA listas")
