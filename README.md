# Portafolio del semestre — Ciclo de Vida del Software

**Gary Inostroza** · AUY1102 · 2026

Este repositorio reúne las cinco prácticas del semestre, cada una contada como un cómic. La idea es mostrar el proceso y no solo el resultado: qué problema había, qué hice, con qué herramienta y qué pasó al final. Cada carpeta tiene su cómic, las evidencias técnicas y un README corto con el resumen.

| # | Práctica | Qué encontrarás | Cómic |
|---|---|---|---|
| 01 | [Evaluación 2](01-evaluacion-2/README.md) | Pruebas unitarias sobre el repositorio AUY1102-Pipeline | [ver](01-evaluacion-2/comic/comic_01_evaluacion_2.png) |
| 02 | [Evaluación 3](02-evaluacion-3/README.md) | Calculadora de reservas y sitio publicado con GitHub Pages | [ver](02-evaluacion-3/comic/comic_02_evaluacion_3.png) |
| 03 | [Pipeline con GitHub Actions](03-pipeline-github-actions/README.md) | Workflow de integración continua con ejecuciones en verde y en rojo | [ver](03-pipeline-github-actions/comic/comic_03_pipeline.png) |
| 04 | [Métricas DORA](04-metricas-dora/README.md) | Las cuatro métricas calculadas sobre el historial del pipeline | [ver](04-metricas-dora/comic/comic_04_dora.png) |
| 05 | [Seguridad](05-seguridad/README.md) | CodeQL, Dependabot y secret scanning, con la alerta y su corrección | [ver](05-seguridad/comic/comic_05_seguridad.png) |

## Miniaturas

| 01 | 02 | 03 |
|---|---|---|
| ![Cómic 1](01-evaluacion-2/comic/comic_01_evaluacion_2.png) | ![Cómic 2](02-evaluacion-3/comic/comic_02_evaluacion_3.png) | ![Cómic 3](03-pipeline-github-actions/comic/comic_03_pipeline.png) |

| 04 | 05 |
|---|---|
| ![Cómic 4](04-metricas-dora/comic/comic_04_dora.png) | ![Cómic 5](05-seguridad/comic/comic_05_seguridad.png) |

## Cómo está armado

- Una rama por práctica (`practica/01-evaluacion-2` … `practica/05-seguridad`), fusionada a `main` con un pull request.
- Commits chicos y con mensaje claro, en formato `tipo: descripción`.
- Versión final `v1.0.0` con su Release.

## Uso de inteligencia artificial

Para que quede claro qué hice yo y qué no:

- **Textos**: los borradores de los cómics y de este README los armé con asistencia de IA y después los reescribí con mis palabras.
- **Ilustraciones**: las viñetas las dibuja un script propio (`generar_comics.py`), que arma los marcos y los globos de texto y pega dentro las capturas de mi trabajo. No hay imágenes generadas por IA.
- **Evidencias y datos**: todas las capturas, los repositorios y los números de las métricas DORA salen de mi trabajo real en el laboratorio. Ninguna fue inventada ni editada.
