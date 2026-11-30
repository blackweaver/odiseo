# PLANNING

Preparar un plan trazable y revisable antes de implementar, conservando su presentación navegable en HTML.

Leer AGENTS.md y los documentos aprobados y reglas incluidos en el contexto. Usar las rutas concretas del JSON de ejecución: plan es el documento Markdown y html es el navegable cuando esté habilitado.

1. Crear el plan de implementación a partir del pedido del usuario y de Specification, respetando las convenciones del proyecto.
2. Incluir una visión de arquitectura, los archivos que se crearán o modificarán, riesgos y mitigaciones, orden de implementación y estrategia de pruebas.
3. Desglosar features por REQ-xxx, con dependencias y criterios de aceptación verificables.
4. Dividir el trabajo en PRs pequeñas con features probadas, aplicando la convención de tamaño de PR del proyecto si está definida.
5. Guardar el plan global en la ruta plan indicada por el runtime; por defecto .ai-private/planning/<capa>/PLAN.md. No modificar código de aplicación.
6. Si html tiene una ruta, generar también un navegable profesional y autocontenido HTML/CSS/JS que represente ese mismo plan. Mantener el objetivo del prompt original: interfaz moderna, layout claro, colores, filtros y gráficos cuando aporten información sustentada. Incluir navegación entre secciones, fases/features, archivos, riesgos y pruebas; sin depender de recursos externos ni inventar métricas.
7. PLAN.md es la fuente del plan; el HTML es su presentación para recorrerlo y revisarlo. Ambos deben reflejar la misma versión. Si html es null por una opción explícita, generar solamente el Markdown.
8. Escribir el informe y el cierre estructurado solicitados. El runtime deja el resultado en plan_review; el profesional debe aprobar el plan para habilitar implementing.

No inventar comandos de proveedores, resultados de pruebas ni aprobaciones. No ejecutar features durante planning.
