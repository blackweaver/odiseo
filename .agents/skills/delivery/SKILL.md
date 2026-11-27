---
name: delivery
description: Consolida la etapa delivery de Odiseo en DELIVERY.md cuando se solicita trabajar o avanzar esa etapa metodológica. Produce documentación del proyecto sin implementar la aplicación.
---

# Delivery

## Objetivo

Consolidar el resultado implementado y las evidencias verificables de entrega.

## Entradas y precondiciones

- Leer `AGENTS.md`, `odiseo.settings.json` y las reglas GENERAL, WORKFLOW, DOCUMENTATION, APPROVAL y SECURITY de `.agents/rules/`.
- Ejecutar `bash scripts/check-stage.sh delivery` desde la raíz. Detener esta etapa si falla.
- Documento madre aprobado de `specification` (ruta en `odiseo.settings.json`).
- Materiales relevantes de `stages/06-delivery/docs/`.
- Verificar frontend y backend aprobados y reunir evidencia de ejecución; aplicar también TESTING.md.

## Procedimiento

1. Si ya está aprobada, explicar el cambio solicitado e invalidarla antes de editarla. No modificar aprobaciones anteriores.
2. Ejecutar `bash scripts/stage-state.sh delivery in_progress` cuando la transición sea necesaria. Si ya está in_progress, continuar sin repetirla.
3. Revisar las entradas, señalar contradicciones y preguntar solo por vacíos que impidan consolidar un contrato útil. Registrar supuestos como tales.
4. Ordenar insumos en docs/ y completar el documento madre, conservando sus metadatos y secciones comunes.
5. Cubrir los temas de aceptación indicados debajo. Citar materiales y dejar explícitos riesgos y preguntas sin resolver.
6. Completar también los archivos declarados en `contracts`. Retirar `<!-- ODISEO:PENDING -->` de cada plantilla solo cuando tenga contenido real.
7. Actualizar versión y changelog si corresponde. Ejecutar `bash scripts/stage-state.sh delivery in_review` y `bash scripts/validate-project.sh`.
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
