# -*- coding: utf-8 -*-
"""Genera los cinco cómics del portafolio con las capturas reales del trabajo."""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
AZUL = (30, 60, 110)
AZUL_CLARO = (226, 236, 248)
AMARILLO = (255, 214, 102)
BLANCO = (255, 255, 255)
GRIS = (74, 82, 96)
BORDE = (40, 52, 72)


def f(size, bold=False):
    ruta = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(ruta, size)


def globo(d, xy, texto, fs=17):
    """Dibuja un globo de diálogo con el texto envuelto."""
    x1, y1, x2, y2 = xy
    d.rounded_rectangle(xy, radius=16, fill=BLANCO, outline=BORDE, width=3)
    d.polygon([(x1 + 40, y2), (x1 + 70, y2 + 22), (x1 + 90, y2)], fill=BLANCO, outline=BORDE)
    lineas = textwrap.wrap(texto, width=int((x2 - x1) / (fs * 0.50)))
    total = len(lineas) * (fs + 6)
    y = y1 + (y2 - y1 - total) / 2
    for ln in lineas:
        d.text((x1 + 14, y), ln, font=f(fs), fill=(25, 30, 40))
        y += fs + 6


def recortar(ruta, caja):
    img = Image.open(ruta).convert("RGB")
    # las capturas de terminal y de GitHub se recortan a la zona útil
    nombre = os.path.basename(ruta).lower()
    w, h = img.size
    if nombre.startswith("actions_"):
        # la zona util es la cabecera del run
        img = img.crop((0, int(h * 0.18), w, int(h * 0.62)))
    elif nombre.startswith(("test_", "alertas", "commit")):
        # la zona util es el resultado en el centro de la terminal
        img = img.crop((int(w * 0.02), int(h * 0.24), int(w * 0.98), int(h * 0.88)))
    ancho, alto = caja
    escala = min(ancho / img.width, alto / img.height)
    return img.resize((int(img.width * escala), int(img.height * escala)), Image.LANCZOS)


def comic(destino, titulo, bajada, paneles):
    columnas = 2
    margen = 40
    ancho_panel = 560
    alto_panel = 430
    filas = (len(paneles) + 1) // columnas
    ancho = margen * 2 + columnas * ancho_panel + 20
    alto_cabecera = 150
    alto = alto_cabecera + filas * (alto_panel + 24) + 70

    img = Image.new("RGB", (ancho, alto), (247, 248, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, ancho, alto_cabecera], fill=AZUL)
    d.text((margen, 34), titulo, font=f(38, True), fill=BLANCO)
    d.text((margen, 92), bajada, font=f(20), fill=(214, 226, 245))
    d.text((ancho - 250, 40), "AUY1102", font=f(22, True), fill=AMARILLO)

    for i, (texto, imagen) in enumerate(paneles):
        fila, col = divmod(i, columnas)
        x = margen + col * (ancho_panel + 20)
        y = alto_cabecera + 20 + fila * (alto_panel + 24)
        d.rounded_rectangle([x, y, x + ancho_panel, y + alto_panel], radius=14,
                            fill=BLANCO, outline=BORDE, width=3)
        # número de viñeta
        d.ellipse([x + 14, y + 14, x + 58, y + 58], fill=AMARILLO, outline=BORDE, width=2)
        num = str(i + 1)
        d.text((x + 14 + (44 - d.textlength(num, font=f(24, True))) / 2, y + 20), num,
               font=f(24, True), fill=BORDE)

        if imagen:
            caja = (ancho_panel - 30, 250)
            mini = recortar(imagen, caja)
            img.paste(mini, (x + (ancho_panel - mini.width) // 2, y + 70))
            globo(d, (x + 20, y + 318, x + ancho_panel - 20, y + alto_panel - 14), texto, fs=16)
        else:
            globo(d, (x + 24, y + 80, x + ancho_panel - 24, y + alto_panel - 24), texto, fs=19)

    d.text((margen, alto - 46), "Gary Inostroza — Ciclo de Vida del Software — 2026",
           font=f(18), fill=GRIS)
    img.save(destino)
    return destino


E1 = os.path.join(BASE, "01-evaluacion-2", "evidencias")
E2 = os.path.join(BASE, "02-evaluacion-3", "evidencias")
E3 = os.path.join(BASE, "03-pipeline-github-actions", "evidencias")
E4 = os.path.join(BASE, "04-metricas-dora", "evidencias")
E5 = os.path.join(BASE, "05-seguridad", "evidencias")

COMICS = [
    (
        os.path.join(BASE, "01-evaluacion-2", "comic", "comic_01_evaluacion_2.png"),
        "Cómic 1: pruebas unitarias",
        "Evaluación 2 — repositorio AUY1102-Pipeline",
        [
            ("El repositorio de la evaluación traía clases de value objects en TypeScript y una suite de pruebas con Jest.",
             None),
            ("Cloné el proyecto, instalé las dependencias con npm y corrí la suite completa: 10 archivos y 18 pruebas en verde.",
             None),
            ("Escribí una prueba para un caso raro: un nombre formado solo por espacios. ¿Se considera vacío?",
             None),
            ("La ejecuté y se puso en rojo. El método devolvía false: solo miraba si el texto era distinto de vacío.",
             os.path.join(E1, "test_rojo.png")),
            ("Revisé el código y encontré la causa: isEmpty no quitaba los espacios antes de comparar.",
             None),
            ("Agregué trim() al método y volví a correr la misma prueba.", None),
            ("Verde. La prueba pasó y la suite completa siguió funcionando.", os.path.join(E1, "test_verde.png")),
            ("Sin esa prueba, un formulario habría aceptado un nombre en blanco y ese dato habría llegado así a la base de datos.",
             None),
        ],
    ),
    (
        os.path.join(BASE, "02-evaluacion-3", "comic", "comic_02_evaluacion_3.png"),
        "Cómic 2: evaluación parcial 3",
        "Sitio de reservas publicado con GitHub Actions",
        [
            ("La evaluación pedía un sitio de reservas publicado solo, sin subir archivos a mano.",
             None),
            ("Armé la calculadora de reservas, sus pruebas y la página que muestra la confirmación.",
             None),
            ("El primer workflow falló: el sitio no se publicaba porque la carpeta no se empaquetaba antes del deploy.",
             None),
            ("Leí el log de la ejecución, agregué el paso de build y volví a subir el cambio.",
             None),
            ("Las cinco pruebas de la calculadora pasan en la ejecución local.", os.path.join(E2, "test_ep3.png")),
            ("El sitio responde y el botón confirma la reserva.", os.path.join(E2, "sitio_reserva.png")),
            ("Dejé el workflow en el repositorio, con los permisos de Pages y el artefacto del sitio.",
             None),
            ("Este trabajo cubre la construcción y la publicación: el tramo del ciclo de vida entre el código y el usuario.",
             None),
        ],
    ),
    (
        os.path.join(BASE, "03-pipeline-github-actions", "comic", "comic_03_pipeline.png"),
        "Cómic 3: pipeline con GitHub Actions",
        "Integración continua en cada push",
        [
            ("Probar y publicar a mano es lento, y si nadie corre las pruebas el error llega igual.",
             None),
            ("Escribí el workflow con disparador on: push y pull_request, jobs de pruebas y de publicación.",
             None),
            ("Cada push ejecuta las pruebas y el análisis; si algo falla, no deja seguir.",
             None),
            ("Rompí la función sumar a propósito y subí el cambio para ver qué pasaba.",
             os.path.join(E3, "actions_rojo.png")),
            ("El pipeline se puso rojo en 44 segundos y marcó el commit como fallido.",
             None),
            ("Corregí la función y volví a subir, esta vez en una rama con pull request.",
             None),
            ("Verde: pasó el pull request y después el merge a la rama principal.", os.path.join(E3, "actions_verde.png")),
            ("Con eso ganamos un guardia automático: nadie publica sin pasar las pruebas.",
             os.path.join(E3, "actions_lista.png")),
        ],
    ),
    (
        os.path.join(BASE, "04-metricas-dora", "comic", "comic_04_dora.png"),
        "Cómic 4: métricas DORA",
        "Cuatro números para saber si entregamos bien",
        [
            ("Para saber si el equipo entrega bien no basta la sensación: hay cuatro métricas que lo muestran.",
             None),
            ("Saqué los datos del historial de ejecuciones del pipeline y de las fechas de cada commit.",
             os.path.join(E3, "actions_lista.png")),
            ("Frecuencia de despliegue: dos publicaciones efectivas en un día.", None),
            ("Lead time: 0,98 y 2,07 minutos; promedio 1,52 minutos desde el commit hasta el sitio publicado.",
             os.path.join(E4, "grafico_lead_time.png")),
            ("Tasa de falla: una de cuatro ejecuciones, 25 %.", None),
            ("Tiempo de recuperación: 34,5 minutos entre la ejecución fallida y la siguiente publicación buena.",
             None),
            ("El resumen queda en una tabla con la ventana de medición y el nivel alcanzado.",
             os.path.join(E4, "tabla_dora.png")),
            ("Acción para mejorar: revisar antes de mergear, que es justo lo que bajó la tasa de falla.",
             None),
        ],
    ),
    (
        os.path.join(BASE, "05-seguridad", "comic", "comic_05_seguridad.png"),
        "Cómic 5: seguridad en el pipeline",
        "CodeQL, Dependabot y secret scanning",
        [
            ("Una vulnerabilidad escondida puede vivir meses sin que nadie la note.",
             None),
            ("Activé CodeQL y Dependabot en el repositorio; el análisis corre en cada push.",
             os.path.join(E5, "alertas_antes.png")),
            ("CodeQL encontró dos problemas reales: inyección de código en una plantilla y una contraseña en el log.",
             None),
            ("El primero armaba HTML con lo que escribía el usuario, sin escaparlo.",
             None),
            ("El segundo escribía la contraseña en texto plano en el mensaje de error.",
             None),
            ("Corregí los dos: escapé la entrada y saqué la contraseña del mensaje.",
             os.path.join(E5, "commit_fix.png")),
            ("Subí el cambio en una rama y abrí el pull request para que CodeQL confirme la corrección.",
             None),
            ("Detectarlo en el pipeline cuesta minutos; detectarlo en producción cuesta clientes.",
             None),
        ],
    ),
]

if __name__ == "__main__":
    for destino, titulo, bajada, paneles in COMICS:
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        comic(destino, titulo, bajada, paneles)
        print("listo:", os.path.basename(destino))
