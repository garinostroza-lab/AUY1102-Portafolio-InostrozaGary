# Práctica 1 — Evaluación 2: pruebas unitarias

Cloné el repositorio AUY1102-Pipeline, que trae clases de *value objects* en TypeScript y una suite de pruebas con Jest. Corrí la suite completa (10 archivos, 18 pruebas) y después escribí una prueba nueva para un caso que no estaba cubierto: un nombre formado solo por espacios.

La prueba se puso en rojo, porque el método `isEmpty` solo revisaba que el texto no estuviera vacío. Agregué `trim()` al método y la prueba pasó, sin romper las demás.

En `evidencias/` están el archivo de prueba, la captura de la ejecución en rojo y en verde, y el diff del arreglo. El repositorio original quedó en [AUY1102-Pipeline](https://github.com/garinostroza-lab/AUY1102-Pipeline).
