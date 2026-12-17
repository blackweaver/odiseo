# Ejecución integrada de Odiseo

`odiseo.py` es el punto de entrada Python multiplataforma. En macOS/Linux se ejecuta con `python3 odiseo.py`; en Windows PowerShell, con `py -3 .\odiseo.py`. `odiseo.cmd` permite instalar un comando global de Windows junto con `odiseo.py`. El archivo `odiseo` sigue disponible como wrapper Bash para macOS/Linux. Todos encuentran el proyecto por `odiseo.settings.json` y ejecutan su `scripts/runtime.py`. `ODISEO_PROJECT_ROOT` permite elegir otra raíz explícitamente.

## Comandos

```bash
odiseo codex planning frontend "Prepará el plan para REQ-001"
odiseo codex feature frontend "Implementá REQ-001"
odiseo codex test frontend "Verificá los criterios de aceptación"
odiseo codex review frontend "Revisá la implementación y su evidencia"
odiseo --dry-run codex planning frontend "Mostrá el contexto que recibiría el proveedor"
odiseo --model MODELO codex planning frontend "Prepará el plan"
```

Se conservan codex, claude, copilot y cursor como proveedores y los argumentos de sus CLI usados por la versión anterior. La ejecución hereda la terminal del usuario; el runtime termina y actualiza el estado cuando finaliza el proceso del proveedor. Cursor conserva la presentación de texto incremental. No se necesitan jq, Bash en Windows ni paquetes Python adicionales. Python 3.9 o posterior es el único requisito de runtime.

Las tareas técnicas siempre reciben la capa después de la tarea. planning usa PLANNING.md; feature y playwright-test usan FEATURE.md; fix y debug usan DEBUG.md; refactor, lint y types usan REFACTOR.md; test, testing y playwright-debug usan TESTING.md; review, audit y suggestions usan REVIEW.md. Son los archivos de `.ai-private/prompts/`, con respaldo de lectura en `templates/ai-private/prompts/` si aún no se creó el espacio local.

chat, explain, commit y pr son consultas sin transición de workflow. Pueden omitir la capa. commit y pr redactan contenido; no hacen commits ni publican PRs. Un texto libre después del proveedor conserva el modo chat. No se ejecutan los comandos npm ni se cargan las instrucciones de otro proyecto que estaban incrustados en el lanzador anterior.

## Controles y transiciones

Todas las tareas técnicas exigen Specification aprobada, dependencias vigentes y hashes válidos. La capa se toma de `execution` en el JSON. El runtime lee sus rutas `directory`, `planFile` y `evidenceFile`; no usa `.ai-private/PLANNING.md`.

- planning puede comenzar desde pending, planning, failed u outdated. En ejecución real pasa a planning y solo termina en plan_review si el proveedor actualizó el plan, generó su navegable HTML cuando esté habilitado y produjo un cierre válido.
- feature, fix, debug, refactor, lint, types y playwright-test requieren implementing o changes_requested con un plan aprobado vigente. changes_requested vuelve a implementing al iniciar la corrección. Al terminar permanecen en implementing: puede haber más features en el mismo plan.
- test, testing y playwright-debug pasan de implementing a testing y requieren el plan aprobado. Desde changes_requested se retoma implementing y luego testing. Deben actualizar la evidencia; outcome passed pasa a in_review y changes_requested solicita correcciones.
- review, audit y suggestions requieren testing o in_review, plan aprobado y evidencia disponible. Pasan a in_review. Los hallazgos pueden dejar changes_requested; sin bloqueos permanecen en revisión humana.

Aprobar el plan y aprobar la implementación siguen siendo acciones explícitas del profesional mediante workflow.py. Ninguna salida del proveedor establece approved. Declarar passed no certifica por sí solo la calidad de la evidencia: la revisión humana sigue pendiente.

Si el proveedor falla o no produce los artefactos requeridos, el runtime devuelve un código distinto de cero y registra la sesión fallida. Marca failed cuando los contratos y controles permiten registrar esa transición. Si se alteraron documentos o estados durante la tarea, comunica la inconsistencia sin repararlos o aprobarlos por su cuenta. No revierte cambios de archivos automáticamente.

Cada capa tiene un bloqueo local para evitar dos tareas concurrentes. Se verifican los contratos antes y después de invocar al proveedor. Las tareas de planning, testing, revisión y consulta comprueban que no se haya cambiado el código de las capas involucradas. Estos controles detectan inconsistencias; no sustituyen los permisos del sistema ni autentican aprobadores.

## Proveedores configurables

`config/providers.json` se lee en cada ejecución. Un proveedor explícito en la línea de comandos tiene prioridad. Para elegir por configuración:

```bash
odiseo auto planning frontend "Prepará el plan"
# También acepta omitir auto:
odiseo planning frontend "Prepará el plan"
```

La resolución usa primero `tasks.<tarea>`, después su familia y luego `default`. Los valores null iniciales no seleccionan proveedor. Ejemplo:

```json
{
  "default": "codex",
  "tasks": {"planning": "claude", "review": "codex"},
  "fallbacks": {"planning": ["codex"]},
  "adapters": {}
}
```

Los fallbacks se usan solo en modo auto y únicamente si no existe el ejecutable principal. Nunca se reintenta con otro proveedor después de lanzar una tarea: podría repetir cambios o consumo. adapters admite, para un proveedor soportado, un array de comando y argumentos fijos; no evalúa texto de shell. El ejecutable debe estar en PATH o ser una ruta absoluta. Los nombres de modelo se pasan con --model; no se traduce un modelo Claude a otro proveedor. Claude conserva sonnet/opus como valores por defecto; los demás usan su propio valor predeterminado.

## Contexto efectivo

`config/context.json` selecciona el contexto por tarea o familia. Se usan las copias locales si existen; las plantillas sirven de respaldo de lectura. No se cargan CLAUDE.md, .claude/rules/ ni archivos heredados de otro proyecto.

El contexto técnico obligatorio incluye AGENTS.md, reglas GENERAL, WORKFLOW, APPROVAL, SECURITY y la de la capa, Specification aprobada y sus contratos declarados, el prompt de la familia y, salvo planning, el plan aprobado. Las revisiones incluyen también la evidencia técnica. No se puede excluir ni truncar un contrato obligatorio: si falta o supera el límite, se bloquea antes de invocar al proveedor.

Selectores disponibles: approved-specification, relevant-specification, relevant-requirements, architecture, design, approved-planning, coding-rules, testing-rules, security-rules, acceptance-criteria, relevant-source-files, existing-tests, repository-tree, git-status, git-diff, review-findings y execution-evidence. reproduction y sanitized-errors usan el pedido explícito; no importan logs o sesiones automáticamente. Un selector desconocido produce error.

Cada sección también puede incluir `files`, un array de rutas relativas para contexto adicional. Se aplican `exclude`, maxChars, maxFileChars y maxSourceFiles. Los archivos de código se seleccionan dentro de la capa; se omiten dependencias, builds, binarios no legibles y .env*. Los diffs se limitan a archivos permitidos. Los planes y prompts de ejecución se incluyen por sus rutas explícitas; no se recorren sesiones ni logs como código. El runtime registra qué archivos cargó y cuáles omitió.

Planning recibe Specification aprobada y sus contratos declarados. Los materiales de `stages/05-specification/docs/` no se cargan automáticamente. La skill Specification debe incorporar en `SPECIFICATION.md` el contexto relevante y el backlog de tickets TCK-xxx. Si un archivo adicional contiene tickets normativos, declararlo en `contracts` para incluirlo en la aprobación y el contexto técnico.

## Artefactos por ejecución

Cada invocación real crea un identificador único y guarda:

- context/<id>.md: prompt efectivo, incluido el contexto seleccionado.
- sessions/<id>.json: tarea, proveedor, capa, rutas, archivos incluidos, resultado y código de salida.
- logs/<id>.log: eventos de inicio y cierre; no es una grabación de la terminal interactiva.
- metrics/<id>.json: duración, tamaño del prompt y resultado. Tokens y costo quedan null cuando no hay medición disponible.
- reports/<capa>/<id>-<tarea>.md: informe escrito por el proveedor.
- reviews/<capa>/<id>.md: hallazgos, para tareas de revisión.
- tmp/<id>.result.json: cierre estructurado de la tarea, escrito por el proveedor.

El plan se escribe exactamente en planFile y la evidencia de pruebas en evidenceFile del JSON. El código de aplicación se escribe en directory de la capa.

Planning genera por defecto también un HTML/CSS/JS navegable y autocontenido junto al plan: PLAN.md y PLAN.html, o el mismo nombre base si planFile tiene otro nombre. El plan desglosa los tickets TCK-xxx de Specification en tareas técnicas, conserva sus relaciones con REQ-xxx y define archivos, dependencias, riesgos, orden, pruebas y PRs pequeñas. Puede agrupar tickets o crear subtareas de planificación, manteniendo la trazabilidad y los criterios aprobados. No amplía el alcance de Specification. El HTML debe representar el mismo plan, permitir navegar tickets y tareas y no inventar métricas. PLAN.md es el plan técnico aprobado que utilizarán las tareas de implementación. Specification sigue siendo la fuente de alcance y aceptación.

El runtime proporciona la ruta html en el JSON de ejecución y comprueba que el archivo exista, no esté vacío, se haya actualizado y tenga una estructura HTML completa antes de aceptar la tarea. La navegabilidad y fidelidad del contenido se revisan humanamente. `--planning false` permite omitirlo explícitamente. En las demás tareas el HTML sigue desactivado por defecto; `--planning true` lo solicita junto al informe. La ruta también queda registrada en la sesión. Los proveedores reciben el protocolo de cierre en el prompt; el usuario no necesita completar esos JSON manualmente.

El cierre debe declarar uno de los outcomes permitidos: completed en planning/implementación/consultas, passed o changes_requested en pruebas, ready_for_human_review o changes_requested en revisión. El runtime exige los artefactos correspondientes y no deduce aprobación del mero código de salida cero.

--dry, --dry-run y -d son alias para inspeccionar el comando, prompt, rutas y selección de contexto. La vista previa no exige etapas aprobadas, integridad vigente, un estado técnico habilitado, plan aprobado, evidencia ni el ejecutable del proveedor instalado. Esas condiciones se muestran como avisos sin bloquearla. Los documentos disponibles se incluyen con su estado actual, incluso si son borradores o fueron modificados después de aprobarse; no se los presenta como contratos vigentes. Los archivos faltantes se señalan como pendientes. La ejecución real sigue exigiendo todos los controles originales.

No se invocan proveedores, toman bloqueos de ejecución, crean artefactos ni modifican archivos o estados. Se conservan validaciones de sintaxis, capa existente, rutas dentro del proyecto, exclusiones y formato de configuración. Si auto todavía no resuelve un proveedor, se muestra un marcador pendiente. Sin tarea, `odiseo codex --dry` lista las formas de comando disponibles; con tarea y capa muestra su vista previa completa.

## Verificación

`tests/test_runtime.py` prueba la integración con CLI simuladas en carpetas temporales. No envía solicitudes a servicios reales. `tests/test_workflow.py` conserva las pruebas del método.
