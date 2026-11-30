# Estados y dependencias

- Leer el JSON y ejecutar los controles antes de cada transición.
- Seguir el grafo requires y requiresExecution del JSON. Delivery exige solo las capas configuradas como necesarias; para esta página estática, frontend.
- Usar stage-state.sh para in_progress/in_review y execution-state.sh para estados técnicos.
- Calcular el bloqueo desde dependencias: blocked no es un estado persistente.
- Invalidar la etapa modificada y sus dependientes antes de reescribir un contrato aprobado.
- Un check verifica y falla ante hashes cambiados; no altera el estado automáticamente.
- Una etapa fallida puede reintentarse; nunca avanzar por el mero éxito de una llamada al modelo.
