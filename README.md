# Odiseo — estructura de orquestación

Las Skills construyen el conocimiento del proyecto. El Bash transforma ese conocimiento en software. El profesional garantiza la coherencia entre ambos.

Esta carpeta implementa la estructura propuesta en el [hilo compartido](https://chatgpt.com/share/6b099b05-cf90-83e9-8d22-1f27ef139a74). Es una base de proyecto, sin decisiones de producto ni framework. Todos los estados comienzan en `pending` y todas las aprobaciones en `null`.

## Empezar

Requisitos: Bash y Python 3.9 o posterior, sin paquetes adicionales. Los controles usan `fcntl` y están preparados para macOS/Linux; en Windows usar un entorno compatible como WSL.

1. Cambiar `project.name` en `odiseo.settings.json` y `project:` en los seis documentos madre al nombre del producto.
2. Agregar el brief en `stages/01-discovery/docs/client-brief.md` y los materiales que ya existan.
3. Pedir al agente: «Lee AGENTS.md y aplica la skill discovery para construir DISCOVERY.md. Deja el resultado en revisión».
4. Revisar el documento madre y decidir su aprobación o corrección. La plantilla no constituye conocimiento aprobado.

```bash
./scripts/validate-project.sh
./scripts/check-stage.sh discovery
./scripts/stage-state.sh discovery in_progress
# El agente consolida el documento madre con los materiales del usuario.
./scripts/stage-state.sh discovery in_review
# El profesional revisa y ejecuta la aprobación de ese entregable:
./scripts/approve-stage.sh discovery --by "Nombre del profesional" --reason "Brief y alcance revisados"
./scripts/check-stage.sh requirements
```

Los ejemplos de aprobación requieren haber completado el documento. El marcador `<!-- ODISEO:PENDING -->` impide aprobar una plantilla sin completar: retirarlo después de sustituir sus contenidos por información real. Los scripts no pueden evaluar por sí solos la calidad semántica ni la aprobación humana.

Para un agente que no descubra `.agents/skills/`, proporcionar explícitamente `AGENTS.md` y el `SKILL.md` correspondiente. Las reglas se leen por referencia; no se asume que todos los proveedores las cargan automáticamente.

## Tres responsabilidades

- **Conocimiento:** `.agents/rules/`, `.agents/skills/` y `stages/` definen y consolidan el proyecto.
- **Ejecución:** el Bash/ai-cli consume especificaciones aprobadas y usa `.ai-private/` para planning, features, pruebas y reviews. El código final vive en frontend/backend y la infraestructura en infrastructure.
- **Gobierno:** `odiseo.settings.json` y `scripts/` verifican dependencias, estados, aprobaciones y vigencia de documentos.

No se ha conectado ni reemplazado un ai-cli existente. Los prompts y la configuración de contexto están preparados para su integración. Ningún script llama a un modelo, transmite contexto o elige un proveedor. `providers.json` comienza con valores `null`; configurarlos no implementa por sí solo los adaptadores.

## Las seis etapas

1. **Discovery:** problema, negocio, usuarios, oportunidad y evidencia.
2. **Requirements:** funciones, restricciones, reglas y criterios medibles; exige Discovery aprobada.
3. **Design:** flujos, pantallas, componentes y accesibilidad; exige Requirements aprobada.
4. **Architecture:** solución técnica y decisiones; exige Requirements y Design aprobadas.
5. **Specification:** contratos precisos de frontend, backend, API, datos y aceptación; exige Requirements, Design y Architecture aprobadas.
6. **Delivery:** resultado y evidencia verificable; exige Specification y las ejecuciones frontend/backend aprobadas.

Cada etapa conserva un documento madre junto a una carpeta `docs/`. El documento madre sintetiza el resultado y sirve de entrada a la siguiente etapa. `docs/` admite notas, PDF, imágenes, transcripciones y otros materiales. La aprobación protege el madre y los archivos declarados en `contracts`; los demás insumos no quedan congelados por defecto. Si un auxiliar pasa a ser normativo, añadirlo a `contracts` antes de aprobar.

Specification incluye en su aprobación `FRONTEND.md`, `BACKEND.md`, `API_CONTRACT.md`, `DATA_MODEL.md`, `ACCEPTANCE_CRITERIA.md` y `openapi.yaml`. Así, cambiar un contrato auxiliar también hace fallar la integridad.

Los seis documentos madre comparten metadatos de proyecto, etapa y versión y trece apartados: resumen, objetivo, alcance, entradas, conocimiento, decisiones, restricciones, dependencias, riesgos, aceptación, preguntas, referencias y cambios. **El status se guarda solo en el JSON.**

## Estados metodológicos

- `pending`: etapa sin iniciar; disponible o bloqueada según sus dependencias.
- `in_progress`: análisis y consolidación en curso.
- `in_review`: documento listo para revisión humana.
- `rejected`: revisión rechazada; requiere correcciones y motivo registrado.
- `approved`: contrato aprobado por el profesional con hashes y fecha.
- `outdated`: trabajo invalidado por cambios propios o de dependencias.
- `failed`: error operativo de ejecución de la skill.

Flujo habitual: `pending → in_progress → in_review → approved`. Desde `in_review` se puede volver a `in_progress` o recibir `rejected`. Desde `rejected`, `outdated` o `failed` se retoma `in_progress`. `in_progress` e `in_review` pueden pasar a `failed`. La aprobación usa su comando específico. Una etapa aprobada debe invalidarse antes de editarla. `blocked` se calcula, no se persiste.

```bash
./scripts/reject-stage.sh design --by "Nombre del profesional" --reason "Corregir el flujo de recuperación"
./scripts/stage-state.sh design in_progress
./scripts/invalidate-stage.sh discovery --reason "Cambió el público objetivo"
./scripts/validate-project.sh
```

Los controles bloquean una etapa si falta alguna aprobación de entrada o cambió el contenido aprobado. Un check **no escribe** estados: detecta el cambio y pide invalidar. La invalidación marca `outdated` las dependientes ya iniciadas, incluidas las capas técnicas y Delivery; las pendientes conservan `pending`. La invalidación no borra archivos y conserva el registro anterior en el historial.

## Ejecución frontend y backend

- `pending`: implementación sin iniciar.
- `planning`: preparación del plan.
- `plan_review`: plan listo para revisión humana.
- `implementing`: plan aprobado y desarrollo en curso.
- `testing`: ejecución de pruebas.
- `in_review`: revisión técnica del resultado.
- `changes_requested`: correcciones solicitadas.
- `approved`: implementación y evidencia aceptadas por el profesional.
- `outdated`: plan o implementación invalidado por cambios.
- `failed`: fallo operativo.

Flujo habitual: `pending → planning → plan_review → implementing → testing → in_review → approved`. `approve-plan` habilita implementing; una transición ordinaria no puede saltar esa aprobación. Desde plan_review se vuelve a planning; desde testing o in_review se solicitan cambios; desde changes_requested se vuelve a implementing o planning. Los estados activos permiten failed; desde failed/outdated se reinicia en planning. Para reabrir una implementación approved, invalidarla primero.

```bash
./scripts/check-stage.sh frontend --execution
./scripts/execution-state.sh frontend planning
# El Bash/ai-cli completa .ai-private/planning/frontend/PLAN.md.
./scripts/execution-state.sh frontend plan_review
python3 scripts/workflow.py approve-plan frontend --execution --by "Nombre del profesional"
# El Bash/ai-cli implementa y ejecuta verificaciones reales.
./scripts/execution-state.sh frontend testing
./scripts/execution-state.sh frontend in_review
# Completar stages/06-delivery/docs/test-results/frontend-evidence.md.
python3 scripts/workflow.py approve frontend --execution --by "Nombre del profesional" --reason "Código y evidencia revisados"
```

Repetir para backend. Los scripts solo controlan el flujo; no ejecutan automáticamente esas tareas. La aprobación técnica guarda hashes del plan, especificaciones, evidencia y archivos de la capa, excluyendo dependencias, builds, entornos y `.env*`. No cubre `infrastructure/`, pruebas externas ni un manifiesto de despliegue: incorporar esos contratos si el proyecto necesita ese alcance. No certifica cobertura ni que las pruebas declaradas hayan pasado; eso exige evidencia y revisión.

Un cambio de plan requiere volver a planning. Para retirar la aprobación de una ejecución y reabrir Delivery: `./scripts/invalidate-stage.sh frontend --execution --reason "Cambio de implementación"`.

Los planes por feature pueden añadirse a planning/frontend o planning/backend. Esta versión controla estados y aprobaciones a nivel de capa; el control individual de cada feature queda para una ampliación del ai-cli.

## Integración y conservación

En el Bash existente, ejecutar `check-stage.sh specification --approved` y `check-stage.sh <capa> --execution` antes de cargar contexto o invocar un proveedor; propagar cualquier código de salida distinto de cero. Leer también el estado permitido para cada tarea: planning para planificar, implementing para feature y los estados correspondientes para probar/revisar. No basta con que existan archivos Markdown.

Versionar reglas, skills, stages, scripts, templates, tests y settings. `.ai-private/` se ignora por defecto; `templates/ai-private/` conserva los recursos iniciales para nuevas copias del proyecto. `./scripts/init-private.sh` recrea archivos faltantes y conserva los existentes. Los cambios locales de prompts/configuración deben trasladarse conscientemente a templates si se desean distribuir. Para continuar una ejecución aprobada en otra máquina también se necesitan sus planes locales exactos: sin ellos el control falla de forma segura.

Copiar evidencia útil de logs/reviews/reports a Delivery antes de cerrar el proyecto. El `.gitignore` conserva expresamente `stages/06-delivery/docs/test-results/`. Este directorio de trabajo está en Google Drive: ignorar en Git **no** impide la sincronización de archivos. `.ai-private` describe su función, no cifra ni protege su contenido. No guardar credenciales ahí.

Los controles usan SHA-256, historial en JSON, bloqueo local y escritura atómica. Son controles de coherencia, **no una autenticación**: cualquier proceso con permiso de escritura podría cambiar el JSON o los scripts. Para exigir una separación técnica de aprobación se necesitarían permisos separados, firmas o revisión protegida. El bloqueo tampoco coordina ediciones simultáneas desde varias máquinas mediante Google Drive.

## Verificar esta base

```bash
./scripts/validate-project.sh
python3 -m unittest discover -s tests -v
```

El primer comando verifica la estructura y coherencia actuales; no exige que las etapas pendientes estén completadas. El segundo prueba los controles en carpetas temporales, sin aprobar ni modificar el proyecto real. Todos los comandos resuelven las rutas desde la ubicación de los scripts, por lo que soportan la ruta actual con espacios.

## Propósito de cada carpeta

- `.agents/`: Instrucciones portables para los agentes del proyecto.
- `.agents/rules/`: Reglas transversales y convenciones específicas por área.
- `.agents/skills/`: Seis procedimientos metodológicos que construyen documentos, sin código de aplicación.
- `.agents/skills/architecture/`: Skill metodológica de architecture.
- `.agents/skills/delivery/`: Skill metodológica de delivery.
- `.agents/skills/design/`: Skill metodológica de design.
- `.agents/skills/discovery/`: Skill metodológica de discovery.
- `.agents/skills/requirements/`: Skill metodológica de requirements.
- `.agents/skills/specification/`: Skill metodológica de specification.
- `.ai-private/`: Espacio local de ejecución del Bash/ai-cli. Ignorado por Git, pero esta ubicación puede sincronizarse por Google Drive. No guardar secretos. Exportar la evidencia final a Delivery. Inicializar o reparar recursos con scripts/init-private.sh, sin sobrescribir los existentes.
- `.ai-private/config/`: Configuración de proveedores y selección de contexto; sin credenciales.
- `.ai-private/context/`: Contexto seleccionado o generado por el Bash para cada tarea.
- `.ai-private/logs/`: Logs operativos locales; revisar y eliminar datos sensibles antes de compartir.
- `.ai-private/metrics/`: Mediciones reales de tokens, costos, duración y resultados.
- `.ai-private/planning/`: Planes técnicos por capa y, cuando se necesite, por feature.
- `.ai-private/planning/backend/`: Planes backend; PLAN.md es el plan global cuya aprobación controla la ejecución.
- `.ai-private/planning/frontend/`: Planes frontend; PLAN.md es el plan global cuya aprobación controla la ejecución.
- `.ai-private/prompts/`: Instrucciones técnicas consumibles por el Bash/ai-cli.
- `.ai-private/reports/`: Informes técnicos intermedios de ejecución.
- `.ai-private/reviews/`: Hallazgos de revisiones técnicas antes de consolidar la evidencia de entrega.
- `.ai-private/sessions/`: Metadatos locales de sesiones e invocaciones.
- `.ai-private/tmp/`: Archivos temporales prescindibles de ejecución.
- `backend/`: Código de la aplicación backend. Se creará desde las especificaciones aprobadas mediante el Bash/ai-cli. El framework y la estructura interna se decidirán en Architecture.
- `frontend/`: Código de la aplicación frontend. Se creará desde las especificaciones aprobadas mediante el Bash/ai-cli. El framework y la estructura interna se decidirán en Architecture.
- `infrastructure/`: Configuración reproducible de infraestructura, entornos y despliegue, según la arquitectura aprobada. No contiene credenciales.
- `scripts/`: Controles independientes del proveedor. Bash como interfaz; Python estándar para JSON, hashes y estado.
- `stages/`: Memoria del proyecto: conocimiento consolidado y materiales de seis etapas.
- `stages/01-discovery/`: Comprender el problema, el negocio, los usuarios y la oportunidad.
- `stages/01-discovery/docs/`: Materia prima y documentos auxiliares de discovery; no sustituyen el documento madre.
- `stages/01-discovery/docs/competitors/`: Referencias de alternativas y competidores.
- `stages/01-discovery/docs/interviews/`: Entrevistas y transcripciones, con fecha y fuente.
- `stages/01-discovery/docs/market-research/`: Investigaciones de mercado y evidencia del problema.
- `stages/01-discovery/docs/meeting-notes/`: Actas, acuerdos y preguntas de reuniones.
- `stages/02-requirements/`: Definir qué debe hacer el producto y cómo se verificará.
- `stages/02-requirements/docs/`: Materia prima y documentos auxiliares de requirements; no sustituyen el documento madre.
- `stages/03-design/`: Definir la experiencia, los flujos, la identidad visual y las interacciones.
- `stages/03-design/docs/`: Materia prima y documentos auxiliares de design; no sustituyen el documento madre.
- `stages/03-design/docs/assets/`: Recursos visuales con fuente, licencia y uso previsto.
- `stages/03-design/docs/branding/`: Referencias y decisiones de identidad visual.
- `stages/03-design/docs/prototypes/`: Prototipos y referencias de interacción.
- `stages/03-design/docs/user-flows/`: Flujos de usuario y recorridos entre pantallas.
- `stages/03-design/docs/wireframes/`: Bocetos de pantallas y estructura de información.
- `stages/04-architecture/`: Definir la solución técnica, sus límites y las decisiones de construcción.
- `stages/04-architecture/docs/`: Materia prima y documentos auxiliares de architecture; no sustituyen el documento madre.
- `stages/04-architecture/docs/decisions/`: Registros ADR: contexto, alternativas, decisión y consecuencias.
- `stages/04-architecture/docs/diagrams/`: Diagramas de componentes, datos y despliegue.
- `stages/05-specification/`: Convertir el conocimiento aprobado en contratos precisos para la ejecución técnica.
- `stages/05-specification/docs/`: Materia prima y documentos auxiliares de specification; no sustituyen el documento madre.
- `stages/05-specification/docs/components/`: Detalle de componentes y su referencia a requisitos y diseño.
- `stages/05-specification/docs/endpoints/`: Detalle de operaciones de API y su relación con el contrato.
- `stages/05-specification/docs/features/`: Desglose de features trazables a REQ-xxx y criterios de aceptación.
- `stages/06-delivery/`: Consolidar el resultado implementado y las evidencias verificables de entrega.
- `stages/06-delivery/docs/`: Materia prima y documentos auxiliares de delivery; no sustituyen el documento madre.
- `stages/06-delivery/docs/performance/`: Mediciones de rendimiento con escenario, entorno y umbral esperado.
- `stages/06-delivery/docs/security-audits/`: Evidencias de revisiones de seguridad y riesgos aceptados.
- `stages/06-delivery/docs/test-results/`: Evidencias estables de pruebas: comando, entorno, fecha, revisión y resultado.
- `templates/`: Recursos versionables para reconstruir el espacio local de ejecución.
- `templates/ai-private/`: Copias iniciales de .ai-private; scripts/init-private.sh las copia solo si faltan archivos.
- `tests/`: Pruebas del método y, cuando exista la aplicación, pruebas compartidas o de integración. test_workflow.py valida los controles de Odiseo en copias temporales.

## Propósito de cada archivo

Los README internos explican la carpeta que los contiene. Las plantillas de materiales señalan qué información reunir; no contienen resultados inventados.

- `.agents/rules/APPROVAL.md`: Revisión y aprobación humana.
- `.agents/rules/BACKEND.md`: Estándares backend.
- `.agents/rules/DOCUMENTATION.md`: Documentación y fuentes.
- `.agents/rules/FRONTEND.md`: Estándares frontend.
- `.agents/rules/GENERAL.md`: Principios comunes.
- `.agents/rules/SECURITY.md`: Seguridad y privacidad.
- `.agents/rules/TESTING.md`: Verificación y evidencia.
- `.agents/rules/WORKFLOW.md`: Estados y dependencias.
- `.agents/skills/architecture/SKILL.md`: Procedimiento para consolidar architecture y solicitar revisión humana.
- `.agents/skills/delivery/SKILL.md`: Procedimiento para consolidar delivery y solicitar revisión humana.
- `.agents/skills/design/SKILL.md`: Procedimiento para consolidar design y solicitar revisión humana.
- `.agents/skills/discovery/SKILL.md`: Procedimiento para consolidar discovery y solicitar revisión humana.
- `.agents/skills/requirements/SKILL.md`: Procedimiento para consolidar requirements y solicitar revisión humana.
- `.agents/skills/specification/SKILL.md`: Procedimiento para consolidar specification y solicitar revisión humana.
- `.ai-private/README.md`: Explica el contenido y uso de `.ai-private/`.
- `.ai-private/config/README.md`: Explica el contenido y uso de `.ai-private/config/`.
- `.ai-private/config/context.json`: Selección declarativa de contexto por tarea para la futura integración con ai-cli; no transmite archivos.
- `.ai-private/config/providers.json`: Asignación local de proveedores por tarea; null significa sin configurar y no invoca ningún servicio.
- `.ai-private/context/README.md`: Explica el contenido y uso de `.ai-private/context/`.
- `.ai-private/logs/README.md`: Explica el contenido y uso de `.ai-private/logs/`.
- `.ai-private/metrics/README.md`: Explica el contenido y uso de `.ai-private/metrics/`.
- `.ai-private/planning/README.md`: Explica el contenido y uso de `.ai-private/planning/`.
- `.ai-private/planning/backend/PLAN.md`: Plan global de backend para revisión humana antes de implementar.
- `.ai-private/planning/backend/README.md`: Explica el contenido y uso de `.ai-private/planning/backend/`.
- `.ai-private/planning/frontend/PLAN.md`: Plan global de frontend para revisión humana antes de implementar.
- `.ai-private/planning/frontend/README.md`: Explica el contenido y uso de `.ai-private/planning/frontend/`.
- `.ai-private/prompts/DEBUG.md`: Prompt técnico: Diagnosticar y corregir un defecto reproducible.
- `.ai-private/prompts/FEATURE.md`: Prompt técnico: Implementar una feature del plan aprobado.
- `.ai-private/prompts/PLANNING.md`: Prompt técnico: Preparar un plan trazable y revisable antes de implementar.
- `.ai-private/prompts/README.md`: Explica el contenido y uso de `.ai-private/prompts/`.
- `.ai-private/prompts/REFACTOR.md`: Prompt técnico: Mejorar estructura manteniendo el comportamiento aprobado.
- `.ai-private/prompts/REVIEW.md`: Prompt técnico: Revisar la implementación contra el plan, contratos y criterios.
- `.ai-private/prompts/TESTING.md`: Prompt técnico: Verificar criterios de aceptación con evidencia reproducible.
- `.ai-private/reports/README.md`: Explica el contenido y uso de `.ai-private/reports/`.
- `.ai-private/reviews/README.md`: Explica el contenido y uso de `.ai-private/reviews/`.
- `.ai-private/sessions/README.md`: Explica el contenido y uso de `.ai-private/sessions/`.
- `.ai-private/tmp/README.md`: Explica el contenido y uso de `.ai-private/tmp/`.
- `.gitignore`: Excluye secretos habituales, dependencias, temporales y .ai-private de Git; conserva las evidencias de entrega.
- `AGENTS.md`: Punto de entrada común para agentes: ubica reglas, skills, estados y límites del flujo.
- `README.md`: Guía de uso, estados, comandos, alcance de los controles e inventario completo de carpetas y archivos.
- `backend/README.md`: Explica el contenido y uso de `backend/`.
- `frontend/README.md`: Explica el contenido y uso de `frontend/`.
- `infrastructure/README.md`: Explica el contenido y uso de `infrastructure/`.
- `odiseo.settings.json`: Fuente única de estados, dependencias, contratos normativos e historial de aprobaciones e invalidaciones.
- `scripts/approve-stage.sh`: Registra una aprobación humana de etapa desde in_review y toma hashes de sus contratos.
- `scripts/check-stage.sh`: Comprueba dependencias e integridad; --approved exige también aprobación del objetivo.
- `scripts/execution-state.sh`: Gestiona transiciones técnicas ordinarias de frontend/backend.
- `scripts/init-private.sh`: Reconstruye .ai-private desde templates/ai-private sin sobrescribir configuración o planes existentes.
- `scripts/invalidate-stage.sh`: Invalida una etapa o ejecución y propaga outdated a dependientes ya iniciadas.
- `scripts/reject-stage.sh`: Registra rechazo humano y motivo de una etapa en revisión.
- `scripts/stage-state.sh`: Gestiona transiciones metodológicas ordinarias, como in_progress e in_review.
- `scripts/validate-project.sh`: Valida estructura, grafo, estados y aprobaciones vigentes sin modificar archivos.
- `scripts/workflow.py`: Implementa la máquina de estados, validación de grafo, hashes SHA-256, historial y escritura atómica con bloqueo local.
- `stages/01-discovery/DISCOVERY.md`: Documento madre de discovery: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/01-discovery/docs/README.md`: Explica cómo guardar y referenciar los materiales de discovery.
- `stages/01-discovery/docs/business-model.md`: Describe cómo genera valor el producto.
- `stages/01-discovery/docs/client-brief.md`: Recoge la solicitud original y sus expectativas.
- `stages/01-discovery/docs/competitors/README.md`: Explica el contenido y uso de `stages/01-discovery/docs/competitors/`.
- `stages/01-discovery/docs/interviews/README.md`: Explica el contenido y uso de `stages/01-discovery/docs/interviews/`.
- `stages/01-discovery/docs/market-research/README.md`: Explica el contenido y uso de `stages/01-discovery/docs/market-research/`.
- `stages/01-discovery/docs/meeting-notes/README.md`: Explica el contenido y uso de `stages/01-discovery/docs/meeting-notes/`.
- `stages/01-discovery/docs/stakeholders.md`: Identifica usuarios, decisores y responsables.
- `stages/02-requirements/REQUIREMENTS.md`: Documento madre de requirements: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/02-requirements/docs/README.md`: Explica cómo guardar y referenciar los materiales de requirements.
- `stages/02-requirements/docs/acceptance-criteria.md`: Formula condiciones observables para validar cada requisito.
- `stages/02-requirements/docs/business-rules.md`: Define restricciones y reglas con identificadores BR-xxx.
- `stages/02-requirements/docs/constraints.md`: Recoge límites de alcance, plazo, presupuesto e integración.
- `stages/02-requirements/docs/functional.md`: Detalla comportamientos con identificadores REQ-xxx.
- `stages/02-requirements/docs/non-functional.md`: Define calidad con identificadores NFR-xxx y umbrales medibles.
- `stages/02-requirements/docs/use-cases.md`: Describe flujos principales, alternativos y errores.
- `stages/02-requirements/docs/user-stories.md`: Describe necesidades de cada rol y su valor.
- `stages/03-design/DESIGN.md`: Documento madre de design: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/03-design/docs/README.md`: Explica cómo guardar y referenciar los materiales de design.
- `stages/03-design/docs/accessibility.md`: Define criterios de teclado, foco, contraste y contenido accesible.
- `stages/03-design/docs/assets/README.md`: Explica el contenido y uso de `stages/03-design/docs/assets/`.
- `stages/03-design/docs/branding/README.md`: Explica el contenido y uso de `stages/03-design/docs/branding/`.
- `stages/03-design/docs/design-system.md`: Documenta estilos, componentes y estados de la interfaz.
- `stages/03-design/docs/figma-references.md`: Registra enlaces y versiones de diseño; Figma es opcional.
- `stages/03-design/docs/prototypes/README.md`: Explica el contenido y uso de `stages/03-design/docs/prototypes/`.
- `stages/03-design/docs/user-flows/README.md`: Explica el contenido y uso de `stages/03-design/docs/user-flows/`.
- `stages/03-design/docs/wireframes/README.md`: Explica el contenido y uso de `stages/03-design/docs/wireframes/`.
- `stages/04-architecture/ARCHITECTURE.md`: Documento madre de architecture: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/04-architecture/docs/README.md`: Explica cómo guardar y referenciar los materiales de architecture.
- `stages/04-architecture/docs/decisions/README.md`: Explica el contenido y uso de `stages/04-architecture/docs/decisions/`.
- `stages/04-architecture/docs/diagrams/README.md`: Explica el contenido y uso de `stages/04-architecture/docs/diagrams/`.
- `stages/04-architecture/docs/infrastructure.md`: Describe entornos, despliegue y operación previstos.
- `stages/04-architecture/docs/integrations.md`: Especifica límites y fallos de servicios externos.
- `stages/04-architecture/docs/scalability.md`: Relaciona volúmenes esperados con límites y decisiones.
- `stages/04-architecture/docs/security.md`: Recoge amenazas, controles y datos sensibles del producto.
- `stages/04-architecture/docs/system-design.md`: Describe componentes, límites y flujos de datos.
- `stages/04-architecture/docs/technology-stack.md`: Compara alternativas y registra las tecnologías elegidas.
- `stages/05-specification/SPECIFICATION.md`: Documento madre de specification: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/05-specification/docs/ACCEPTANCE_CRITERIA.md`: Relaciona cada REQ con feature, prueba y evidencia esperada.
- `stages/05-specification/docs/API_CONTRACT.md`: Define operaciones, payloads, autorización, errores y compatibilidad.
- `stages/05-specification/docs/BACKEND.md`: Contrato de servicios, permisos y lógica de negocio.
- `stages/05-specification/docs/DATA_MODEL.md`: Define entidades, relaciones, invariantes y migraciones.
- `stages/05-specification/docs/FRONTEND.md`: Contrato de pantallas, componentes y estados a implementar.
- `stages/05-specification/docs/README.md`: Explica cómo guardar y referenciar los materiales de specification.
- `stages/05-specification/docs/components/README.md`: Explica el contenido y uso de `stages/05-specification/docs/components/`.
- `stages/05-specification/docs/endpoints/README.md`: Explica el contenido y uso de `stages/05-specification/docs/endpoints/`.
- `stages/05-specification/docs/features/README.md`: Explica el contenido y uso de `stages/05-specification/docs/features/`.
- `stages/05-specification/docs/openapi.yaml`: Contrato de API legible por herramientas, inicialmente sin endpoints; queda incluido en la aprobación de Specification.
- `stages/06-delivery/DELIVERY.md`: Documento madre de delivery: síntesis autocontenida que se revisa y entrega a la etapa siguiente.
- `stages/06-delivery/docs/README.md`: Explica cómo guardar y referenciar los materiales de delivery.
- `stages/06-delivery/docs/deployment.md`: Registra el procedimiento y el resultado real de despliegue.
- `stages/06-delivery/docs/known-issues.md`: Declara limitaciones, impacto, mitigación y responsable.
- `stages/06-delivery/docs/maintenance.md`: Registra responsables, monitoreo, respaldo y operación.
- `stages/06-delivery/docs/performance/README.md`: Explica el contenido y uso de `stages/06-delivery/docs/performance/`.
- `stages/06-delivery/docs/release-notes.md`: Resume cambios y requisitos pendientes de la entrega.
- `stages/06-delivery/docs/security-audits/README.md`: Explica el contenido y uso de `stages/06-delivery/docs/security-audits/`.
- `stages/06-delivery/docs/test-results/README.md`: Explica el contenido y uso de `stages/06-delivery/docs/test-results/`.
- `stages/06-delivery/docs/test-results/backend-evidence.md`: Resumen verificable para la aprobación técnica de backend.
- `stages/06-delivery/docs/test-results/frontend-evidence.md`: Resumen verificable para la aprobación técnica de frontend.
- `stages/06-delivery/docs/user-manual.md`: Explica cómo utilizar las funciones entregadas.
- `templates/ai-private/README.md`: Plantilla versionable de `.ai-private/README.md`: Explica el contenido y uso de `.ai-private/`.
- `templates/ai-private/config/README.md`: Plantilla versionable de `.ai-private/config/README.md`: Explica el contenido y uso de `.ai-private/config/`.
- `templates/ai-private/config/context.json`: Plantilla versionable de `.ai-private/config/context.json`: Selección declarativa de contexto por tarea para la futura integración con ai-cli; no transmite archivos.
- `templates/ai-private/config/providers.json`: Plantilla versionable de `.ai-private/config/providers.json`: Asignación local de proveedores por tarea; null significa sin configurar y no invoca ningún servicio.
- `templates/ai-private/context/README.md`: Plantilla versionable de `.ai-private/context/README.md`: Explica el contenido y uso de `.ai-private/context/`.
- `templates/ai-private/logs/README.md`: Plantilla versionable de `.ai-private/logs/README.md`: Explica el contenido y uso de `.ai-private/logs/`.
- `templates/ai-private/metrics/README.md`: Plantilla versionable de `.ai-private/metrics/README.md`: Explica el contenido y uso de `.ai-private/metrics/`.
- `templates/ai-private/planning/README.md`: Plantilla versionable de `.ai-private/planning/README.md`: Explica el contenido y uso de `.ai-private/planning/`.
- `templates/ai-private/planning/backend/PLAN.md`: Plantilla versionable de `.ai-private/planning/backend/PLAN.md`: Plan global de backend para revisión humana antes de implementar.
- `templates/ai-private/planning/backend/README.md`: Plantilla versionable de `.ai-private/planning/backend/README.md`: Explica el contenido y uso de `.ai-private/planning/backend/`.
- `templates/ai-private/planning/frontend/PLAN.md`: Plantilla versionable de `.ai-private/planning/frontend/PLAN.md`: Plan global de frontend para revisión humana antes de implementar.
- `templates/ai-private/planning/frontend/README.md`: Plantilla versionable de `.ai-private/planning/frontend/README.md`: Explica el contenido y uso de `.ai-private/planning/frontend/`.
- `templates/ai-private/prompts/DEBUG.md`: Plantilla versionable de `.ai-private/prompts/DEBUG.md`: Prompt técnico: Diagnosticar y corregir un defecto reproducible.
- `templates/ai-private/prompts/FEATURE.md`: Plantilla versionable de `.ai-private/prompts/FEATURE.md`: Prompt técnico: Implementar una feature del plan aprobado.
- `templates/ai-private/prompts/PLANNING.md`: Plantilla versionable de `.ai-private/prompts/PLANNING.md`: Prompt técnico: Preparar un plan trazable y revisable antes de implementar.
- `templates/ai-private/prompts/README.md`: Plantilla versionable de `.ai-private/prompts/README.md`: Explica el contenido y uso de `.ai-private/prompts/`.
- `templates/ai-private/prompts/REFACTOR.md`: Plantilla versionable de `.ai-private/prompts/REFACTOR.md`: Prompt técnico: Mejorar estructura manteniendo el comportamiento aprobado.
- `templates/ai-private/prompts/REVIEW.md`: Plantilla versionable de `.ai-private/prompts/REVIEW.md`: Prompt técnico: Revisar la implementación contra el plan, contratos y criterios.
- `templates/ai-private/prompts/TESTING.md`: Plantilla versionable de `.ai-private/prompts/TESTING.md`: Prompt técnico: Verificar criterios de aceptación con evidencia reproducible.
- `templates/ai-private/reports/README.md`: Plantilla versionable de `.ai-private/reports/README.md`: Explica el contenido y uso de `.ai-private/reports/`.
- `templates/ai-private/reviews/README.md`: Plantilla versionable de `.ai-private/reviews/README.md`: Explica el contenido y uso de `.ai-private/reviews/`.
- `templates/ai-private/sessions/README.md`: Plantilla versionable de `.ai-private/sessions/README.md`: Explica el contenido y uso de `.ai-private/sessions/`.
- `templates/ai-private/tmp/README.md`: Plantilla versionable de `.ai-private/tmp/README.md`: Explica el contenido y uso de `.ai-private/tmp/`.
- `tests/README.md`: Explica el contenido y uso de `tests/`.
- `tests/test_workflow.py`: Pruebas funcionales de bloqueos, aprobaciones, contratos, invalidación y ejecución en proyectos temporales.
