---
name: specification
description: Consolida la etapa specification de Odiseo en SPECIFICATION.md cuando se solicita trabajar o avanzar esa etapa metodológica. Produce documentación del proyecto sin implementar la aplicación.
---

# Specification

## Objetivo

Convertir el conocimiento aprobado en contratos precisos para la ejecución técnica.

## Entradas y precondiciones

- Leer `AGENTS.md`, `odiseo.settings.json` y las reglas GENERAL, WORKFLOW, DOCUMENTATION, APPROVAL y SECURITY de `.agents/rules/`.
- Ejecutar `bash scripts/check-stage.sh specification` desde la raíz. Detener esta etapa si falla.
- Documento madre aprobado de `requirements` (ruta en `odiseo.settings.json`).
- Documento madre aprobado de `design` (ruta en `odiseo.settings.json`).
- Documento madre aprobado de `architecture` (ruta en `odiseo.settings.json`).
- Materiales relevantes de `stages/05-specification/docs/`.


## Procedimiento

1. Si ya está aprobada, explicar el cambio solicitado e invalidarla antes de editarla. No modificar aprobaciones anteriores.
2. Ejecutar `bash scripts/stage-state.sh specification in_progress` cuando la transición sea necesaria. Si ya está in_progress, continuar sin repetirla.
3. Revisar las entradas, señalar contradicciones y preguntar solo por vacíos que impidan consolidar un contrato útil. Registrar supuestos como tales.
4. Leer los materiales disponibles en docs/ con sus nombres originales y consolidar el documento madre. No crear subcarpetas ni exigir plantillas auxiliares. Si faltan datos que bloqueen la etapa, pedirlos de forma concreta; ajustar la profundidad al tamaño del proyecto.
5. Cubrir los temas de aceptación indicados debajo. Citar materiales y dejar explícitos riesgos y preguntas sin resolver.
6. El único entregable obligatorio es el documento madre. Completar auxiliares solo si el proyecto los necesita y están declarados en `contracts`. Retirar `<!-- ODISEO:PENDING -->` cuando el contenido esté consolidado; agregar materiales no equivale a aprobar la etapa.
7. Actualizar versión y changelog si corresponde. Ejecutar `bash scripts/stage-state.sh specification in_review` y `bash scripts/validate-project.sh`.
8. Informar el entregable y lo que requiere revisión humana. Si ocurre un error operativo, registrar failed con su motivo; los vacíos de información no son automáticamente un fallo de ejecución.

## Contenido específico

- Features y referencias REQ-xxx.
- Especificación frontend.
- Backend, contrato de API y modelo de datos solo si aplican; consolidarlos en SPECIFICATION.md y señalar cuando no se necesitan.
- Criterios de aceptación y plan de verificación.
- Orden sugerido de implementación.

## Salida y límites

`stages/05-specification/SPECIFICATION.md`, con auxiliares referenciados en docs/ y estado final `in_review`.

No generar código de aplicación, ejecutar etapas posteriores, desplegar ni aprobar el resultado. No imponer un proveedor de IA ni un stack.
