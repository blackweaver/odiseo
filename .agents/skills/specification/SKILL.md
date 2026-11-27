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
4. Ordenar insumos en docs/ y completar el documento madre, conservando sus metadatos y secciones comunes.
5. Cubrir los temas de aceptación indicados debajo. Citar materiales y dejar explícitos riesgos y preguntas sin resolver.
6. Completar también los archivos declarados en `contracts`. Retirar `<!-- ODISEO:PENDING -->` de cada plantilla solo cuando tenga contenido real.
7. Actualizar versión y changelog si corresponde. Ejecutar `bash scripts/stage-state.sh specification in_review` y `bash scripts/validate-project.sh`.
8. Informar el entregable y lo que requiere revisión humana. Si ocurre un error operativo, registrar failed con su motivo; los vacíos de información no son automáticamente un fallo de ejecución.

## Contenido específico

- Features y referencias REQ-xxx.
- Especificación frontend.
- Especificación backend.
- Contrato de API.
- Modelo de datos.
- Criterios de aceptación y plan de verificación.
- Orden sugerido de implementación.

## Salida y límites

`stages/05-specification/SPECIFICATION.md`, con auxiliares referenciados en docs/ y estado final `in_review`.

No generar código de aplicación, ejecutar etapas posteriores, desplegar ni aprobar el resultado. No imponer un proveedor de IA ni un stack.
