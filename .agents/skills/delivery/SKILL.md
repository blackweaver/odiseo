---
name: delivery
description: Consolida la etapa delivery de Odiseo en DELIVERY.md cuando se solicita trabajar o avanzar esa etapa metodológica. Produce documentación del proyecto sin implementar la aplicación.
---

# Delivery

## Objetivo

Consolidar el resultado implementado y las evidencias verificables de entrega.

## Entradas y precondiciones

- Leer `AGENTS.md`, `odiseo.settings.json` y las reglas GENERAL, WORKFLOW, DOCUMENTATION, APPROVAL y SECURITY de `.agents/rules/`.
- Ejecutar `python3 scripts/workflow.py check delivery` desde la raíz. Detener esta etapa si falla.
- Documento madre aprobado de `specification` (ruta en `odiseo.settings.json`).
- Materiales relevantes de `stages/06-delivery/docs/`.
- Verificar únicamente las capas de `requiresExecution` en el JSON y reunir evidencia real; aplicar TESTING.md. Esta página estática exige frontend, sin exigir backend.

## Procedimiento

1. Si ya está aprobada, explicar el cambio solicitado e invalidarla antes de editarla. No modificar aprobaciones anteriores.
2. Ejecutar `python3 scripts/workflow.py state delivery in_progress` cuando la transición sea necesaria. Si ya está in_progress, continuar sin repetirla.
3. Revisar las entradas, señalar contradicciones y preguntar solo por vacíos que impidan consolidar un contrato útil. Registrar supuestos como tales.
4. Leer los materiales disponibles en docs/ con sus nombres originales y consolidar el documento madre. No crear subcarpetas ni exigir plantillas auxiliares. Si faltan datos que bloqueen la etapa, pedirlos de forma concreta; ajustar la profundidad al tamaño del proyecto.
5. Cubrir los temas de aceptación indicados debajo. Citar materiales y dejar explícitos riesgos y preguntas sin resolver.
6. El único entregable obligatorio es el documento madre. Completar auxiliares solo si el proyecto los necesita y están declarados en `contracts`. Retirar `<!-- ODISEO:PENDING -->` cuando el contenido esté consolidado; agregar materiales no equivale a aprobar la etapa.
7. Actualizar versión y changelog si corresponde. Ejecutar `python3 scripts/workflow.py state delivery in_review` y `python3 scripts/workflow.py validate`.
8. Informar el entregable y lo que requiere revisión humana. Si ocurre un error operativo, registrar failed con su motivo; los vacíos de información no son automáticamente un fallo de ejecución.

## Contenido específico

- Versión y alcance entregado.
- Requisitos implementados y pendientes.
- Pruebas y evidencia verificable.
- Revisiones y riesgos aceptados.
- Despliegue y reversión.
- Operación y mantenimiento.
- Aceptación de entrega.

## Salida y límites

`stages/06-delivery/DELIVERY.md`, con auxiliares referenciados en docs/ y estado final `in_review`.

No generar código de aplicación, ejecutar etapas posteriores, desplegar ni aprobar el resultado. No imponer un proveedor de IA ni un stack.
