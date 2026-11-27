---
name: discovery
description: Consolida la etapa discovery de Odiseo en DISCOVERY.md cuando se solicita trabajar o avanzar esa etapa metodológica. Produce documentación del proyecto sin implementar la aplicación.
---

# Discovery

## Objetivo

Comprender el problema, el negocio, los usuarios y la oportunidad.

## Entradas y precondiciones

- Leer `AGENTS.md`, `odiseo.settings.json` y las reglas GENERAL, WORKFLOW, DOCUMENTATION, APPROVAL y SECURITY de `.agents/rules/`.
- Ejecutar `bash scripts/check-stage.sh discovery` desde la raíz. Detener esta etapa si falla.
- Brief y materiales del usuario; no hay etapa previa.
- Materiales relevantes de `stages/01-discovery/docs/`.


## Procedimiento

1. Si ya está aprobada, explicar el cambio solicitado e invalidarla antes de editarla. No modificar aprobaciones anteriores.
2. Ejecutar `bash scripts/stage-state.sh discovery in_progress` cuando la transición sea necesaria. Si ya está in_progress, continuar sin repetirla.
3. Revisar las entradas, señalar contradicciones y preguntar solo por vacíos que impidan consolidar un contrato útil. Registrar supuestos como tales.
4. Ordenar insumos en docs/ y completar el documento madre, conservando sus metadatos y secciones comunes.
5. Cubrir los temas de aceptación indicados debajo. Citar materiales y dejar explícitos riesgos y preguntas sin resolver.
6. Completar también los archivos declarados en `contracts`. Retirar `<!-- ODISEO:PENDING -->` de cada plantilla solo cuando tenga contenido real.
7. Actualizar versión y changelog si corresponde. Ejecutar `bash scripts/stage-state.sh discovery in_review` y `bash scripts/validate-project.sh`.
8. Informar el entregable y lo que requiere revisión humana. Si ocurre un error operativo, registrar failed con su motivo; los vacíos de información no son automáticamente un fallo de ejecución.

## Contenido específico

- Problema y evidencia.
- Público objetivo y necesidades.
- Propuesta de valor.
- Objetivos medibles y métricas.
- Actores y responsables.
- Hipótesis por validar.

## Salida y límites

`stages/01-discovery/DISCOVERY.md`, con auxiliares referenciados en docs/ y estado final `in_review`.

No generar código de aplicación, ejecutar etapas posteriores, desplegar ni aprobar el resultado. No imponer un proveedor de IA ni un stack.
