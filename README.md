# Odiseo — orquestación simple

Las Skills construyen el conocimiento del proyecto. La CLI de Odiseo transforma ese conocimiento en software. El profesional garantiza la coherencia entre ambos.

## Requisitos

- Python 3.9 o posterior, sin paquetes adicionales. En macOS/Linux usá `python3`; en Windows PowerShell, `py -3`.
- Para ejecutar tareas reales, instalá y configurá la CLI de al menos un proveedor compatible, como Codex, Claude, Copilot o Cursor. La vista previa `--dry` no necesita un proveedor instalado.
- Bash es opcional. Solo se usa en el wrapper corto `odiseo` de macOS/Linux. La invocación directa con Python no requiere Bash. En Windows podés usar `py -3 .\odiseo.py` o `odiseo.cmd`.

## Cómo trabajar en cada etapa

Cada etapa tiene solamente su documento madre y una carpeta libre de materiales:

```text
stages/
  01-analysis/
    ANALYSIS.md
    docs/
  02-requirements/
    REQUIREMENTS.md
    docs/
  03-design/
    DESIGN.md
    docs/
  04-architecture/
    ARCHITECTURE.md
    docs/
  05-specification/
    SPECIFICATION.md
    docs/
  06-delivery/
    DELIVERY.md
    docs/
```

1. Poné en docs/ uno o varios `.md`, imágenes u otros materiales que ya tengas, con los nombres que prefieras. Por ejemplo, `caracteristicas.md`, `logo.png` y `background.jpg`. No hay formularios ni subcarpetas obligatorias.
2. Pedile a la skill de la etapa que lea esos materiales y consolide el documento madre. El documento puede ser breve; debe dejar claro lo necesario para avanzar. La skill pregunta únicamente por datos faltantes que bloqueen el trabajo.
3. La skill deja la etapa en `in_review`. Revisás el documento madre, lo aprobás y se habilita la siguiente etapa.

Agregar materiales no aprueba ni cierra automáticamente la etapa. Las imágenes pueden referenciarse desde varias etapas sin duplicarlas. Un docs/ vacío tampoco bloquea una etapa si sus entradas aprobadas ya aportan lo necesario.

Los archivos `.gitkeep` están vacíos: mantienen las carpetas docs/ en Git y no hay que completarlos. Los demás auxiliares son opcionales. Si un contrato adicional debe quedar congelado por la aprobación, declararlo en `contracts` del JSON; por defecto esa lista está vacía y solo se protege el documento madre.

## Etapas y documentos

- `ANALYSIS.md`: objetivo, público, propuesta de valor, alcance y dudas relevantes.
- `REQUIREMENTS.md`: requisitos identificados, prioridades y criterios verificables.
- `DESIGN.md`: estructura de la página, identidad, recursos, comportamiento y accesibilidad.
- `ARCHITECTURE.md`: decisiones técnicas, organización, publicación y límites.
- `SPECIFICATION.md`: instrucciones implementables para frontend, aceptación e integraciones si aplican. Backend, API y datos se describen aquí solamente cuando hagan falta.
- `DELIVERY.md`: resultado, evidencia real, publicación y limitaciones.

Cada madre conserva metadatos de proyecto, etapa y versión, con `status:` debajo de `stage:`. `odiseo.settings.json` es la fuente de verdad del estado: los scripts sincronizan el encabezado al cambiarlo y los checks detectan discrepancias. Para cambiar estados, usar los scripts. La aprobación incluye el encabezado final con `status: approved` en sus hashes. Las plantillas comienzan con `status: pending`. El marcador `<!-- ODISEO:PENDING -->` impide aprobar una plantilla sin consolidar; retirarlo después de completar su contenido.

## Ejemplo para comenzar

Poné tus materiales en `stages/01-analysis/docs/` y pedí: «Aplicá la skill analysis, leé los materiales de docs/ y consolidá ANALYSIS.md. Dejalo en revisión».

```bash
python3 scripts/workflow.py check analysis
# Solo al comenzar, si todavía no está in_progress:
python3 scripts/workflow.py state analysis in_progress
# Después de consolidar el documento madre:
python3 scripts/workflow.py state analysis in_review
# Lo ejecuta el profesional tras revisar ese entregable:
python3 scripts/workflow.py approve analysis --by "Ricardo"
python3 scripts/workflow.py check requirements
```

Analysis → Requirements → Design → Architecture → Specification es el recorrido antes del planning técnico. Delivery va después de la implementación.

## Cuándo crear el diseño en Figma

Para esta onepage, conviene crear la propuesta visual **durante Design y antes de aprobar esa etapa**. El recorrido recomendado es:

1. Tener Requirements aprobado y consolidar un primer `stages/03-design/DESIGN.md` con estructura, contenido, identidad, recursos y acción principal.
2. Usar ese documento como brief para crear el diseño en Figma. Agregar las referencias visuales que ayuden a explicar la dirección buscada.
3. Revisar la propuesta de escritorio y móvil, pedir ajustes y registrar las decisiones finales y el enlace de Figma en `DESIGN.md`.
4. Dejar Design en `in_review` para la revisión humana. Aprobar la etapa cuando el documento y la propuesta visual sean coherentes; después continuar con Architecture y Specification.

Figma es un apoyo para este proyecto, no un archivo adicional obligatorio para todos los proyectos de Odiseo. `DESIGN.md` sigue siendo el documento madre: debe explicar las decisiones necesarias aunque quien lo lea no abra Figma. Si Design ya estuviera aprobado y necesitara cambios, primero invalidá la etapa siguiendo los controles del proyecto.

### Cómo preparar las referencias

Podés usar enlaces de Behance, One Page Love u otras fuentes. Acompañá cada enlace con **qué te interesa y para qué**: por ejemplo, la jerarquía tipográfica del encabezado, el espacio entre secciones o la ubicación de la acción principal. Las referencias orientan la propuesta; la identidad de Odiseo y los requisitos del proyecto guían las decisiones. Usá recursos propios o con permiso de uso.

Podés dejar esos enlaces y comentarios directamente en `DESIGN.md`. Si tenés imágenes o notas adicionales, usá el `docs/` de la etapa con los nombres que prefieras; no hace falta crear otro documento.

### Prompt de ejemplo, paso a paso

Reemplazá los campos entre corchetes y eliminá las referencias que no uses. Podés pedirlo desde un agente con acceso al proyecto y a Figma. Si lo pegás directamente en una herramienta de Figma, adjuntá o pegá el brief, los requisitos y los recursos necesarios: las rutas locales por sí solas no le dan acceso a esos archivos.

```text
Creá una propuesta visual editable en Figma Design para la onepage de Odiseo.

Destino: [ENLACE DEL ARCHIVO DE FIGMA, O INDICAR CREAR UNO NUEVO].

1. LEER EL BRIEF
   - Usá stages/03-design/DESIGN.md como brief principal.
   - Consultá los requisitos aprobados de stages/02-requirements/REQUIREMENTS.md.
   - Identificá objetivo, público, contenido, secciones y acción principal.
   - Si falta una decisión indispensable, preguntame antes de resolverla.
     No inventes requisitos, testimonios ni resultados del producto.

2. REVISAR LA IDENTIDAD Y LOS RECURSOS
   - Usá el logo, background, paleta y tipografías referenciados en el brief.
   - Respetá las decisiones de marca ya documentadas.
   - Si un recurso o una fuente no está disponible, indicámelo antes de sustituirlo.

3. ANALIZAR LAS REFERENCIAS VISUALES
   Referencia A — Behance:
   - Enlace: [URL DEL DISEÑO].
   - Me interesa: [EJ.: JERARQUÍA TIPOGRÁFICA Y COMPOSICIÓN DEL ENCABEZADO].
   - Aplicarlo en: [SECCIÓN O ELEMENTO DE ODISEO].

   Referencia B — One Page Love:
   - Enlace: [URL DEL DISEÑO].
   - Me interesa: [EJ.: RITMO ENTRE SECCIONES Y VISIBILIDAD DEL BOTÓN PRINCIPAL].
   - Aplicarlo en: [SECCIÓN O ELEMENTO DE ODISEO].

   Referencia C — opcional:
   - Enlace: [URL].
   - Me interesa: [ASPECTO CONCRETO].
   - Aplicarlo en: [SECCIÓN O ELEMENTO DE ODISEO].

   - Adaptá esas ideas a la identidad y al contenido de Odiseo.
   - No copies páginas completas ni incorpores recursos ajenos sin permiso.
   - Si no podés consultar un enlace, avisame; no supongas su contenido.

4. ORGANIZAR LA PÁGINA
   - Seguí las secciones y el orden definidos en el brief.
   - Cuidá la jerarquía de lectura y la visibilidad de la acción principal.
   - Si proponés cambiar la estructura, explicá el motivo y pedime validación.

5. CONSTRUIR EL DISEÑO EDITABLE
   - Prepará versiones de escritorio y móvil, con sus dimensiones indicadas.
   - Usá capas con nombres claros, texto editable y auto layout.
   - Creá componentes reutilizables para los elementos que se repitan.
   - Organizá los estilos de color y tipografía de forma consistente.
   - Explicá cómo se adapta la composición entre ambas versiones.

6. DEFINIR INTERACCIONES Y REVISAR
   - Mostrá los estados relevantes de botones y navegación.
   - Conectá las interacciones principales en un prototipo, cuando aplique.
   - Revisá legibilidad, contraste, espaciado y orden de lectura.
   - Documentá el comportamiento de teclado y foco previsto donde corresponda.
   - Comprobá que el diseño cubra los requisitos y use los recursos acordados.

7. PRESENTAR PARA REVISIÓN
   - Entregá el enlace al archivo con el diseño y el prototipo, si corresponde.
   - Resumí las decisiones visuales y qué tomaste de cada referencia.
   - Señalá dudas pendientes y lo que deba verificarse al implementar.
   - El resultado queda sujeto a mi revisión; no apruebes la etapa automáticamente.
```

Después de revisar Figma, pedile a la skill design que incorpore el enlace y las decisiones aceptadas en `DESIGN.md`, actualice su versión y deje la etapa en revisión. Podés guardar capturas en `stages/03-design/docs/` si te resultan útiles. La aprobación se realiza con los controles habituales de Odiseo; el enlace de Figma por sí solo no cambia el estado.

## Comenzar otro proyecto

`templates/stages/` conserva los seis documentos madre iniciales y sus docs/ vacíos. `templates/odiseo.settings.json` conserva estados pending, aprobaciones nulas e historiales vacíos. Analysis mantiene allí su plantilla breve, anterior a la consolidación del proyecto actual.

Para empezar de nuevo en una copia del proyecto, archivar primero stages/, el JSON y .ai-private/; después copiar las plantillas y ejecutar `python3 scripts/init_private.py` (en Windows, `py -3 scripts/init_private.py`). No basta con reemplazar los documentos: también deben restaurarse los estados y los recursos locales para no heredar aprobaciones ni planes anteriores. El procedimiento completo está en [templates/README.md](templates/README.md).

Estas plantillas no se sincronizan con el trabajo de stages/ ni lo reemplazan automáticamente. Su configuración inicial requiere frontend para Delivery y deja backend opcional; ajustar el alcance para cada proyecto.

## Estados y controles

- `pending`: sin iniciar; disponible o bloqueada según sus dependencias.
- `in_progress`: elaboración del documento madre.
- `in_review`: listo para revisión humana.
- `rejected`: requiere correcciones, con motivo registrado.
- `approved`: documento revisado y aceptado, con versión y hashes SHA-256.
- `outdated`: trabajo invalidado por cambios propios o en sus dependencias.
- `failed`: error operativo al ejecutar la tarea.

Flujo habitual: `pending → in_progress → in_review → approved`. Desde rejected, outdated o failed se retoma in_progress. Para editar una etapa aprobada, invalidarla primero. El bloqueo se calcula desde las dependencias; no se persiste como otro estado.

```bash
python3 scripts/workflow.py reject analysis --by "Ricardo" --reason "Aclarar el público"
python3 scripts/workflow.py invalidate analysis --reason "Cambio de alcance"
python3 scripts/workflow.py validate
```

Los checks verifican integridad sin escribir estados. Invalidar marca outdated las dependientes ya iniciadas y conserva los archivos y el historial. Las etapas pendientes siguen pendientes.

## Cómo correr el nuevo comando Odiseo

Esta guía usa frontend porque este proyecto es una onepage estática. REQ-001, REQ-002 y TCK-001 son ejemplos: reemplazalos por los requisitos y tickets de tu Specification aprobada. Ejecutá cada paso cuando corresponda; los ejemplos no son un script para correr todo de una vez.

### 1. Ubicate en el proyecto

Abrí una terminal en la carpeta raíz que contiene `odiseo.settings.json`. Podés usar la terminal integrada de VS Code.

Los ejemplos de esta guía usan `odiseo` como nombre de un lanzador global instalado en el `PATH`. En macOS/Linux, ese lanzador es un wrapper Bash que busca la raíz del proyecto y luego ejecuta el runtime Python. En Windows, `odiseo.cmd` hace lo mismo desde `cmd.exe` o PowerShell. La lógica de tareas, proveedores, estados y bloqueos está en Python.

Para ejecutar directamente desde la copia del proyecto, sin el wrapper Bash, usá `python3 odiseo.py` en macOS/Linux o `py -3 .\odiseo.py` en Windows PowerShell. `odiseo.py` encuentra la raíz y llama a `scripts/runtime.py`.

```sh
command -v odiseo
odiseo --help
```

```powershell
Get-Command odiseo
odiseo --help
```

La consulta debería mostrar la ruta del ejecutable, por ejemplo `~/bin/odiseo` en macOS/Linux o la ruta de `odiseo.cmd` en Windows. Si el comando global todavía no está disponible en otra computadora, desde la raíz podés usar la copia del repositorio:

```sh
python3 odiseo.py codex --dry
```

```powershell
py -3 .\odiseo.py codex --dry
```

`scripts/runtime.py` carga los prompts y el contexto y llama al proveedor. `scripts/workflow.py` controla estados y aprobaciones. Para instalar el comando global en Windows, colocá `odiseo.cmd` y `odiseo.py` juntos en una carpeta incluida en `PATH`. En macOS/Linux, el archivo `odiseo` puede instalarse en `~/bin`. En todos los casos se necesita la estructura completa del proyecto, no solamente el lanzador.

El comando global también funciona desde una subcarpeta del proyecto, como frontend/. Para indicar la raíz desde una ubicación externa:

```sh
ODISEO_PROJECT_ROOT="/ruta/a/tu/proyecto" odiseo codex --dry
```

```powershell
$env:ODISEO_PROJECT_ROOT = "C:\ruta\a\tu\proyecto"
odiseo codex --dry
```

Los comandos `python3` de esta guía se ejecutan desde la raíz en macOS/Linux. En Windows PowerShell, reemplazá `python3` por `py -3`. Los wrappers `.sh` se conservan como comodidad para Bash en macOS/Linux; la CLI principal y los controles no requieren Bash.

### 2. Entendé las partes del comando

```text
odiseo <proveedor> <tarea> <capa> "pedido"
```

En esta sintaxis, `odiseo` representa el lanzador global. Si corrés el proyecto sin instalarlo, anteponé el comando Python de tu sistema a los ejemplos.

Por ejemplo:

```bash
odiseo codex feature frontend "Implementá REQ-001 según el plan aprobado"
```

- `odiseo`: el ejecutable global.
- `codex`: el proveedor que hará el trabajo. También se aceptan claude, copilot y cursor, con sus CLI instaladas y configuradas para uso real.
- `feature`: la tarea; por ejemplo planning, feature, test o review.
- `frontend`: la capa sobre la que se trabaja y cuyo plan se utilizará.
- El texto entre comillas: tu pedido concreto. Las comillas mantienen el mensaje como un argumento aunque contenga espacios.

En un proyecto que incluya backend, se usa backend en esa posición. La carpeta de código, el plan y la evidencia de cada capa se obtienen del JSON, independientemente del sistema operativo. En esta página no hace falta implementar ni aprobar backend.

### 3. Inspeccioná primero con --dry

Estos comandos se pueden usar aunque las etapas todavía estén pendientes:

```bash
# Listar las tareas y sus formas de invocación:
odiseo codex --dry
# Ver el comando del proveedor, los prompts, el contexto y las rutas de planning:
odiseo codex --dry planning frontend "Prepará el plan para REQ-001"
# Inspeccionar qué recibiría una tarea feature:
odiseo codex --dry feature frontend "Implementá REQ-001"
```

`--dry`, `--dry-run` y `-d` son equivalentes. La vista previa muestra `Comando:`, los archivos incluidos y omitidos, las rutas de ejecución y el prompt. Los avisos indican qué bloquearía una ejecución real, por ejemplo Specification pendiente o un plan todavía inexistente. Un borrador se muestra con su estado actual; verlo en la vista previa no lo aprueba.

La vista previa no llama al proveedor ni genera PLAN.md o PLAN.html; tampoco cambia archivos ni estados. No requiere que el ejecutable del proveedor esté instalado. El formato de los argumentos, las rutas, las exclusiones y la existencia de la capa siguen comprobándose. Para hacer el trabajo real, quitá solamente `--dry` y asegurate de cumplir las precondiciones.

### 4. Generá el planning después de aprobar Specification

Primero consolidá y aprobá Analysis, Requirements, Design, Architecture y Specification mediante sus skills y controles. Podés comprobar si ya está habilitado el trabajo técnico:

```bash
python3 scripts/workflow.py check specification --approved
```

Cuando esa comprobación sea correcta:

```bash
odiseo codex planning frontend "Prepará el plan técnico con los tickets TCK aprobados en Specification. Vinculá tareas con REQ, archivos, dependencias, pruebas y PRs"
```

Planning comienza desde pending, planning, failed u outdated. El comando real pasa la capa a planning y, al finalizar correctamente, la deja en plan_review. Debe producir:

```text
.ai-private/planning/frontend/PLAN.md
.ai-private/planning/frontend/PLAN.html
```

El Markdown traduce los tickets aprobados de Specification en tareas técnicas y contiene su trazabilidad con REQ, archivos que se crearán o modificarán, riesgos, orden, pruebas y división en PRs pequeñas. No cambia el alcance ni los criterios de aceptación de los tickets. Es la fuente del plan que después utilizará feature. El HTML es la presentación navegable del mismo contenido, con tickets, tareas, fases y filtros. Ambos deben estar actualizados antes de pasar a revisión.

Abrí PLAN.md en VS Code. En macOS podés abrir el navegable con:

```sh
# macOS:
open .ai-private/planning/frontend/PLAN.html
# Linux:
xdg-open .ai-private/planning/frontend/PLAN.html
```

```powershell
Start-Process .ai-private/planning/frontend/PLAN.html
```

Odiseo registra el resultado cuando termina el proceso del proveedor. Mientras ese proceso siga abierto, la tarea todavía está en curso. Planning prepara el trabajo; no implementa la aplicación.

### 5. Revisá y aprobá el plan

Si el plan necesita cambios antes de aprobarlo, devolvelo a planning y pedí una nueva versión:

```bash
python3 scripts/workflow.py state frontend planning --execution
odiseo codex planning frontend "Ajustá el plan: separá navegación y sección principal en features independientes"
```

Este retorno corresponde a un plan que está en plan_review. Después de leer y aceptar el plan definitivo, el profesional ejecuta:

```bash
python3 scripts/workflow.py approve-plan frontend --execution --by "Ricardo"
```

El comando registra quién lo aprobó, su hash y las dependencias, y habilita implementing. No se debe aprobar por el solo hecho de que el proveedor terminó sin errores.

### 6. Implementá una o varias features

Con el plan aprobado:

```bash
odiseo codex feature frontend "Implementá REQ-001: la sección principal definida en el plan"
odiseo codex feature frontend "Implementá REQ-002: la navegación definida en el plan"
```

Cada llamada lee el mismo plan aprobado y el contexto correspondiente. El código se genera o modifica en frontend/, con los archivos y la organización indicados por el plan. Los informes y registros van en .ai-private/. La capa permanece en implementing para poder trabajar en más de una feature antes de probar el conjunto.

También existen debug, fix, refactor, lint, types y playwright-test para tareas dentro del alcance del plan. Usalas cuando correspondan a tu stack y al trabajo definido; no es obligatorio ejecutar todas.

### 7. Ejecutá las pruebas

Cuando el conjunto de features esté listo:

```bash
odiseo codex test frontend "Ejecutá las verificaciones definidas en el plan, contrastá los criterios de aceptación y documentá los resultados reales"
```

Odiseo pasa la capa a testing y el proveedor realiza las verificaciones que correspondan al proyecto. La evidencia se guarda en:

```text
stages/06-delivery/docs/frontend-evidence.md
```

Si las verificaciones declaradas pasan y se generó la evidencia, la capa queda en in_review. Si se declaran fallos, queda en changes_requested. El runtime comprueba los artefactos y el resultado declarado; la calidad de las pruebas y de su evidencia requiere revisión.

### 8. Revisá y corregí

Con evidencia disponible y la capa en testing o in_review:

```bash
odiseo codex review frontend "Revisá los cambios contra el plan, los requisitos y la evidencia. Indicá hallazgos concretos y su severidad"
```

La revisión genera hallazgos en `.ai-private/reviews/frontend/<id>.md` y un informe de ejecución. Si solicita cambios, la capa queda en changes_requested. Si está lista para decisión humana, permanece en in_review; review no aprueba la implementación.

Para corregir hallazgos de pruebas o revisión:

```bash
odiseo codex fix frontend "Corregí los hallazgos documentados respetando el plan aprobado"
odiseo codex test frontend "Volvé a verificar los criterios después de las correcciones"
odiseo codex review frontend "Revisá nuevamente el resultado y la evidencia"
```

Fix retoma implementing desde changes_requested y carga los hallazgos y la evidencia disponibles. Si vos detectás una corrección mientras está en in_review, podés registrarla antes de ejecutar fix:

```bash
python3 scripts/workflow.py state frontend changes_requested --execution --reason "Corregir la navegación por teclado antes de aceptar"
```

### 9. Aprobá la implementación y prepará Delivery

Cuando el profesional revise y acepte el resultado en in_review:

```bash
python3 scripts/workflow.py approve frontend --execution --by "Ricardo"
python3 scripts/workflow.py check delivery
```

La aprobación registra código, evidencia, plan y especificaciones. Para esta onepage estática solo hace falta frontend aprobado. Después, pedí al agente del chat que aplique la skill delivery y consolide DELIVERY.md con las evidencias reales. Cuando ese documento quede en in_review y lo aceptes:

```bash
python3 scripts/workflow.py approve delivery --by "Ricardo"
```

Aprobar frontend y aprobar Delivery son decisiones distintas: la primera acepta la implementación; la segunda acepta la documentación y evidencia final de entrega. La skill delivery no publica la página por sí misma.

### Opciones y ejemplos adicionales

Para elegir un modelo, usá un nombre disponible en el proveedor; MODELO_DEL_PROVEEDOR es un marcador que debés reemplazar:

```bash
odiseo codex --dry --model MODELO_DEL_PROVEEDOR planning frontend "Inspeccioná el plan con este modelo"
```

Para inspeccionar un planning sin generar el HTML en su ejecución real:

```bash
odiseo codex --dry --planning false planning frontend "Prepará solamente el plan Markdown"
```

Si elegís esa variante, quitá --dry para ejecutarla cuando el workflow lo permita. En las demás tareas el HTML está desactivado por defecto; --planning true lo solicita junto al informe.

Para cambiar de proveedor explícitamente, mantené tarea, capa y pedido:

```bash
odiseo claude --dry planning frontend "Prepará el mismo planning"
odiseo copilot --dry feature frontend "Implementá la feature del plan"
odiseo cursor --dry review frontend "Revisá código y evidencia"
```

Para usar selección por tarea, editá `.ai-private/config/providers.json`. Por ejemplo:

```json
{
  "default": "codex",
  "tasks": {"planning": "claude", "review": "codex"},
  "fallbacks": {},
  "adapters": {}
}
```

Con esa configuración, auto elige Claude para planning y Codex para review:

```bash
odiseo auto --dry planning frontend "Inspeccioná el proveedor configurado"
# También se puede omitir auto:
odiseo --dry planning frontend "Inspeccioná el proveedor configurado"
```

El proveedor explícito siempre tiene prioridad sobre providers.json. Los valores null iniciales no seleccionan ninguno; si todavía no configuraste auto, la vista previa lo señala.

Para consultas y redacción que no alteren el workflow:

```bash
odiseo codex explain "Explicame la arquitectura del proyecto"
odiseo codex commit "Redactá un mensaje para los cambios actuales"
odiseo codex pr "Redactá un título y una descripción de PR"
```

Estas tareas invocan la IA en modo consultivo. commit y pr redactan textos: no ejecutan commits ni publican PRs.

### Dónde queda cada resultado

- Código de la aplicación: frontend/ o la carpeta directory de la capa configurada.
- Plan y navegable: planFile del JSON y su HTML con el mismo nombre base; en frontend, PLAN.md y PLAN.html.
- Evidencia de pruebas: evidenceFile del JSON; en este proyecto, `stages/06-delivery/docs/frontend-evidence.md`.
- Informes: `.ai-private/reports/frontend/<id>-<tarea>.md`.
- Hallazgos de revisión: `.ai-private/reviews/frontend/<id>.md`.
- Contexto efectivo enviado al proveedor: `.ai-private/context/<id>.md`.
- Metadatos de cada ejecución: `.ai-private/sessions/<id>.json`.
- Eventos de inicio/cierre y métricas: `.ai-private/logs/` y `.ai-private/metrics/`. Tokens y costos no medidos quedan en null.

`<id>` representa un identificador único de ejecución; no es un nombre que tengas que escribir. El runtime informa la ruta del informe al comenzar. Los registros son locales y están excluidos de Git por defecto; conservar la evidencia de entrega en stages/.

### Cómo interpretar errores frecuentes

- **Specification no está aprobada:** terminá y aprobá las etapas metodológicas hasta Specification. Mientras tanto podés inspeccionar con --dry.
- **Falta una tarea o capa / capa desconocida:** usá `odiseo codex planning frontend "Pedido"`. Para listar las formas de comando, usá `odiseo codex --dry`.
- **El estado actual no permite la tarea:** verificá `execution.frontend.status` en el JSON. No cambies el estado manualmente para saltar un control; usá el paso o script correspondiente.
- **El plan aprobado cambió:** no vuelvas a aprobarlo silenciosamente. Invalidá la ejecución y prepará una nueva versión para revisión humana.
- **Falta contexto obligatorio:** completá o restaurá el archivo indicado antes de ejecutar. Si el proveedor ya fue invocado y no produjo el cierre o el HTML, inspeccioná el informe y la sesión de esa ejecución. La tarea no avanza por el solo código de salida cero.
- **No se encontró el ejecutable del proveedor:** para la ejecución real debe estar instalado y configurado. --dry permite conocer el comando aunque no esté disponible.
- **No se encontró un proyecto Odiseo:** ejecutá desde la raíz o una subcarpeta del proyecto, o indicá ODISEO_PROJECT_ROOT.

Si necesitás rehacer un plan que ya estaba aprobado:

```bash
python3 scripts/workflow.py invalidate frontend --execution --reason "Cambió el alcance del plan"
odiseo codex planning frontend "Prepará una nueva versión con el alcance actualizado"
```

Esto invalida también una entrega dependiente que ya se hubiera iniciado. Conserva los archivos para revisarlos; después será necesario aprobar el nuevo plan y verificar nuevamente el resultado.

Más detalle sobre proveedores, contexto y el protocolo de ejecución en [scripts/RUNTIME.md](scripts/RUNTIME.md).

## Carpetas y archivos de soporte

- `AGENTS.md`: entrada común para agentes. Deben recibirlo explícitamente si su herramienta no lo descubre.
- `odiseo.settings.json`: estados, dependencias, contratos opcionales, aprobaciones e historial.
- `.gitignore`: exclusiones de secretos, temporales y dependencias.
- `.agents/rules/`: GENERAL, WORKFLOW, DOCUMENTATION, APPROVAL y SECURITY establecen las reglas comunes; FRONTEND y BACKEND las convenciones por capa; TESTING la verificación y evidencia.
- `.agents/skills/<etapa>/SKILL.md`: instrucciones para producir el documento madre de cada etapa, sin generar código de aplicación ni aprobarlo.
- `scripts/workflow.py`: comprueba dependencias e integridad, transiciona estados y registra aprobaciones, rechazos e invalidaciones; `--execution` selecciona una capa técnica.
- `odiseo.py`: lanzador Python de la CLI, compatible con macOS, Linux y Windows.
- `odiseo` y los archivos `scripts/*.sh`: wrappers Bash de conveniencia para macOS/Linux.
- `odiseo.cmd`: lanzador de Windows para PowerShell y `cmd.exe`.
- `scripts/runtime.py`: integra tareas, proveedores, contexto y artefactos con los controles del proyecto.
- `scripts/RUNTIME.md`: uso y contrato de esa integración.
- `scripts/workflow.py`: implementación común de estados, hashes, grafo, historial y escrituras atómicas con bloqueo local.
- `scripts/init_private.py`: reconstruye archivos faltantes de .ai-private sin sobrescribir los existentes.
- `frontend/`: código de la página. `backend/` queda reservado como opcional. `infrastructure/` contiene configuración de publicación cuando haga falta.
- `tests/test_workflow.py`: pruebas de los controles en copias temporales. `tests/test_runtime.py` prueba proveedores simulados, contexto, rutas y ciclo de tareas; no llama a servicios reales ni aprueba el proyecto actual. Los README internos explican las carpetas que los contienen.

`.ai-private/` es el espacio local de la CLI: config contiene `providers.json` y `context.json`; prompts contiene PLANNING, FEATURE, REVIEW, DEBUG, REFACTOR y TESTING; planning contiene los planes por capa. context, sessions, reviews, reports, logs, metrics y tmp guardan contexto, sesiones, revisiones, informes, registros, métricas y temporales respectivamente.

`templates/ai-private/` conserva las copias iniciales versionables de esos recursos. `.ai-private/` se excluye de Git; no se sincroniza automáticamente con templates. Copiar la evidencia útil a Delivery antes de cerrar la entrega. Para continuar una ejecución aprobada en otra máquina se necesita también el plan local exacto.

Los controles de estado son locales: `--by` registra un nombre, no autentica una identidad. Si hace falta separación técnica de aprobaciones, incorporar permisos separados, firmas o CI protegido. El bloqueo evita ejecuciones simultáneas en el mismo equipo; no coordina ediciones desde varias máquinas por Google Drive. Si se guarda el proyecto en una carpeta sincronizada, ignorar archivos en Git no impide su sincronización; no guardar secretos en .ai-private.

## Verificación

```bash
python3 scripts/workflow.py validate
python3 -m unittest discover -s tests -v
```

Validar comprueba la estructura y las aprobaciones vigentes; las etapas pendientes no necesitan estar completas. En Windows PowerShell, reemplazá `python3` por `py -3`. Las pruebas verifican el flujo en carpetas temporales, incluido el uso de docs/ libres y la entrega con solo frontend.
