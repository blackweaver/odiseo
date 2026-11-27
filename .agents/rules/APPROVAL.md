# Revisión y aprobación humana

- La IA puede preparar un entregable y dejarlo en in_review; el humano decide su aceptación.
- approve-stage.sh exige --by y registra fecha UTC, versión y hashes del documento, contratos y dependencias.
- Las plantillas con ODISEO:PENDING no pueden aprobarse.
- El plan técnico requiere approve-plan antes de implementar; la implementación necesita otra aprobación.
- Ante rechazo, registrar motivo y volver a trabajar mediante la transición correspondiente.
- No ejecutar una aprobación en nombre del humano sin autorización explícita para ese entregable.
- Los registros locales no autentican al aprobador. Permisos separados, firmas o CI deben añadirse si se necesita una garantía externa.
