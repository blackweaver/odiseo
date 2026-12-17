---
project: odiseo-project
stage: analysis
status: approved
version: 0.3.1
workflow_version: 1.0.0
---

# ANALYSIS

## Propósito y evidencia disponible

El proyecto consiste en una página para presentar Odiseo a empresarios con cartera de clientes que desarrollan aplicaciones y necesitan presentar mejores presupuestos y mejores tiempos. El alcance y el público fueron confirmados por el usuario el 2026-11-27; la aclaración se conserva en Fuentes.

Odiseo se define en el [brief](docs/odiseo.md) como un sistema de orquestación de IA para realizar proyectos organizados por pasos. Cada paso debe quedar ideado, desarrollado y auditado humanamente antes de avanzar. El contexto generado alimenta el siguiente paso y los cambios requieren revisar sus efectos río arriba y río abajo.

La necesidad de negocio confirmada es mejorar la propuesta que estos empresarios presentan a sus clientes en presupuesto y tiempos. Como interpretación de trabajo, «mejores presupuestos» significa estimaciones mejor fundamentadas y explicables, y «mejores tiempos» incluye plazos más previsibles y la posibilidad de reducir el tiempo de preparación o ejecución. El usuario no ha priorizado estas dimensiones ni confirmado que busque precios menores.

La hipótesis que conecta Odiseo con esa necesidad es que aclarar el proyecto por etapas, conservar contexto y revisar cambios puede reducir omisiones y retrabajo, aportando mejores bases para estimar y comunicar alcance, esfuerzo y plazos. No hay entrevistas, presupuestos comparados, casos de clientes ni mediciones aportadas que demuestren ese efecto. La página debe presentar una propuesta de valor sin convertirla en una garantía de ahorro o rapidez.

## Público objetivo y necesidades

El público prioritario son empresarios que desarrollan aplicaciones para una cartera de clientes existente. La página debe conectar con su responsabilidad de preparar propuestas y comprometer presupuestos y tiempos ante esos clientes. No se ha definido tamaño de empresa, ubicación, sector de sus clientes ni experiencia previa con IA.

Necesidad confirmada: presentar mejores presupuestos y mejores tiempos. Necesidades complementarias inferidas, por validar:

- Contar con información suficiente para explicar qué incluye una propuesta y sobre qué supuestos se estima.
- Reconocer incertidumbres y cambios que puedan afectar el presupuesto o el plazo.
- Conservar las decisiones del proyecto para reducir aclaraciones repetidas y retrabajo.
- Mantener revisión profesional de los resultados producidos con IA.

Los clientes de estos empresarios son beneficiarios indirectos potenciales de propuestas más claras; no constituyen el visitante prioritario de esta versión.

## Propuesta de valor y acción principal

Propuesta de valor para revisión: **Odiseo organiza el desarrollo de aplicaciones con IA en pasos conectados y revisados por profesionales, para ayudar a preparar presupuestos mejor fundamentados y planificar tiempos con mayor claridad.**

La página debe permitir que el empresario reconozca su necesidad, entienda cómo funciona el proceso y evalúe si Odiseo puede servirle para sus proyectos. La explicación debe relacionar el método con decisiones de negocio, sin exigir conocimientos de orquestación de IA.

Como hipótesis comercial, se propone invitar al visitante a conversar sobre la aplicación de Odiseo a un proyecto de su cartera. La llamada a la acción y el canal de contacto requieren confirmación; no son decisiones tomadas por el usuario. El resultado mínimo confirmado de la página es presentar y explicar Odiseo a ese público. No se presupone registro, descarga, compra ni disponibilidad de una plataforma de autoservicio.

## Alcance y restricciones

El alcance confirmado es una página de presentación de Odiseo. El [README](../../README.md) la encuadra como onepage estática. La aclaración del usuario resuelve la diferencia entre el brief, que describe el sistema, y el entregable, que presenta ese sistema.

La página explicará el problema de negocio, la propuesta de valor, el trabajo por pasos y la intervención humana. Desarrollar el sistema de orquestación, calcular presupuestos automáticamente, gestionar clientes o ejecutar proyectos desde la página queda fuera de esta versión.

Los logos y la paleta son materiales disponibles de identidad. Se toma el español como idioma inicial propuesto, por el contexto de la conversación y la existencia del logo en español; debe revisarse antes de fijar los contenidos. La variante inglesa no implica una versión bilingüe.

Esta etapa no decide composición visual, stack, proveedor de IA, precios ni mecanismo de publicación. Tampoco da por disponibles testimonios, casos de éxito o cifras de mejora.

## Objetivos medibles y métricas propuestas

El objetivo de la página es que empresarios del público definido comprendan cómo Odiseo propone ayudarlos a mejorar sus presupuestos y tiempos. No existen líneas base, metas numéricas ni plazos confirmados. Se proponen estas mediciones para revisión humana:

- **Comprensión:** proporción de participantes del público objetivo que, después de leer, pueden explicar para quién es Odiseo, cómo funciona y qué relación tiene con presupuestos y tiempos. Se mide mediante una prueba de lectura; muestra y umbral por acordar.
- **Relevancia percibida:** proporción de participantes que identifican un proyecto de su cartera en el que evaluarían Odiseo y pueden explicar por qué. Se mide en la misma prueba; meta por acordar.
- **Interés comercial, condicionado a confirmar la acción:** número de consultas de empresarios con proyectos de aplicaciones y proporción de visitas que generan esa consulta. Canal, registro, período y meta por acordar; esta propuesta no exige integrar analítica ni formularios.

La eficacia del sistema requiere validación separada. Para sostener futuras afirmaciones de negocio se propone comparar proyectos o ejercicios equivalentes con y sin el método: tiempo de preparación del presupuesto, desviación entre esfuerzo estimado y real, y desviación entre plazo previsto y real. No son métricas de éxito atribuibles a la página ni resultados ya obtenidos.

La revisión de esta etapa de análisis debe confirmar que alcance, público, necesidad y propuesta de valor reflejan la intención del proyecto. Las metas y el canal comercial se mantienen explícitamente abiertos para concretarlos antes de especificar su medición o implementación.

## Actores y responsabilidades

- **Responsable de Odiseo:** Ricardo Castillo, al pie de esta página dirá by Ricardo Castillo y un enlace a www.ricardocastillo.com. El será el responsable quien define el posicionamiento, valida las afirmaciones y decide la aceptación del documento. Esto en principio, a futuro puede ser un sistema vendido a una empresa.
- **Empresario visitante:** evalúa la utilidad de Odiseo para su cartera de proyectos; es el público principal de la comunicación y de las pruebas de comprensión.
- **Profesional revisor dentro del método:** audita el trabajo antes de avanzar, según el brief. La página debe explicar ese papel; su identidad y operativa pertenecen al servicio o sistema presentado.
- **Clientes del empresario:** reciben sus presupuestos y compromisos de tiempos; son beneficiarios indirectos potenciales, sin intervención funcional prevista en la página.
- **IA asistente:** ayuda a organizar y producir contexto. La aceptación metodológica del trabajo corresponde a una persona.

Una misma persona podría cubrir varios roles; no se asume que exista un equipo ni una estructura organizativa específica. Está pensado para que un profesional FullStack empiece en Analysis y termine en Delivery.

## Hipótesis (revisadas y validadas)

- El público objetivo relaciona la claridad del proyecto y el control de cambios con la calidad de sus presupuestos y tiempos.
- El contexto persistente y la revisión por etapas ayudan a reducir omisiones o retrabajo que afectan las estimaciones.
- La revisión humana aporta valor suficiente para justificar su esfuerzo y duración.
- La página no tiene una calculadora de presupuestos, esto es labor de las empresas que contratan el servicio de orquestación y al profesinal, en este caso Ricardo Castillo.
- Una reunión con los potenciales clientes de Odiseo es el siguiente paso una vez esté concluida esta One Page.

Preguntas pendientes para revisión y concreción posterior:

1. ¿Qué dimensión se prioriza: preparar propuestas más rápido, estimar mejor, reducir tiempos de ejecución o combinar esas mejoras?
La promesa es calidad, eficiencia y mejora de tiempos.
2. ¿Se adopta la invitación a conversar sobre un proyecto? En ese caso, ¿por qué canal y quién responde?
Las propuestas serán conversadas por WhatsApp, luego un mail formal y posteriormente para mostrar el orquesdtador under the hood.
3. ¿Cómo se ofrece Odiseo actualmente y qué evidencia verificable puede mostrarse?
Todavía no se ofrece, no verá luz hasta que la One Page de este primer piloto usando el orquestador, esté terminada y revisada.
4. ¿Qué metas, muestra y período se usarán para validar comprensión e interés?
La meta es que se contrate el servicio de orquestación con una seña del 20% antes de empezar.

## Fuentes y registro de cambios

- [odiseo.md](docs/odiseo.md): fuente del concepto, secuencia de pasos, acumulación de contexto y auditoría humana.
- [odiseo-final.png](docs/odiseo-final.png): identidad Odiseo con el lema «On board the journey».
- [paleta-de-colores.jpeg](docs/paleta-de-colores.jpeg): referencia visual con los colores `#1D2C40`, `#364959`, `#7CA2A6`, `#F2EDDF` y `#D9B4A7`.
- [README.md](../../README.md): contexto interno del alcance como página estática y del proceso metodológico; no constituye evidencia de mercado.
- **Aclaración directa del usuario, conversación del 2026-11-27:** «una página para presentar Odiseo y está dirigido a empresarios con cartera de clientes que desarrollan aplicaciones y hoy necesitan presentar mejores presupuestos y mejores tiempos». Fuente de la decisión de alcance, el segmento y la necesidad de negocio; no constituye validación con clientes.

No hay etapa anterior ni documentos madre aprobados de entrada.

- **0.3.1 — 2026-12-17:** renombre de Discovery a Analysis; se actualizan el identificador de etapa, la ruta y las referencias asociadas. Queda pendiente de revisión humana.
- **0.3.0 — 2026-11-27:** incorporación del alcance y público confirmados por el usuario; propuesta orientada a presupuestos y tiempos, métricas de la página separadas de la validación del sistema y acción comercial identificada como hipótesis. Retiro del marcador de plantilla tras revisar el contenido.
- **0.2.0 — 2026-11-27:** consolidación preliminar de los materiales; alcance, público y resultado principal pendientes en esa versión.
- **0.1.0:** plantilla inicial.
