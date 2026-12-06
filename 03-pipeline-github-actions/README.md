# Práctica 3 — Pipeline con GitHub Actions

El workflow se activa con cada push y cada pull request, corre las pruebas y publica el sitio. Si algo falla, la ejecución queda en rojo y el cambio no pasa.

Para probarlo rompí a propósito la función `sumar`: el pipeline se puso en rojo en 44 segundos. Después corregí, subí el cambio en una rama con pull request y la ejecución quedó en verde.

En `evidencias/` están las capturas de la ejecución fallida, la ejecución correcta y la lista completa de ejecuciones.
