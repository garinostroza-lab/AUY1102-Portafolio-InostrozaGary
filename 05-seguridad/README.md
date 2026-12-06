# Práctica 5 — Seguridad en el pipeline

Activé el análisis de CodeQL y Dependabot en el repositorio. CodeQL encontró dos problemas reales: inyección de código al armar una plantilla con lo que escribe el usuario, y una contraseña escrita en el log.

Corregí los dos: escapé la entrada y saqué la contraseña del mensaje. El cambio quedó en una rama con su pull request para que el análisis confirme la corrección. Dependabot mantiene sus alertas de dependencias, que se resuelven actualizando el lockfile.

En `evidencias/` están la captura de las alertas, el script que las consulta y la captura del commit que las corrige.
