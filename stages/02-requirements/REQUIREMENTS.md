---
project: odiseo-project
stage: requirements
status: approved
version: 0.2.1
workflow_version: 1.0.0
---

# REQUIREMENTS

## Propósito, alcance y lectura de las fuentes

La primera versión es una onepage estática de presentación de Odiseo dirigida a empresarios que desarrollan aplicaciones para una cartera de clientes. Debe explicar cómo la orquestación de IA con revisión profesional ayuda a definir alcance, fundamentar presupuestos y planificar tiempos; el visitante debe poder contactar a Ricardo Castillo para conversar sobre un proyecto.

El contrato parte del documento madre de [Analysis, actualmente versión 0.3.1](../01-analysis/ANALYSIS.md) (F1); su versión 0.3.0 estuvo aprobada antes del renombre y el contenido actualizado ahora requiere revisión. También parte de [Notes.md](docs/Notes.md) (F2). F1 conserva párrafos iniciales con decisiones abiertas y respuestas posteriores que las concretan: se adopta la orientación a calidad, eficiencia y mejora de tiempos, el contacto inicial por WhatsApp y el seguimiento formal por correo. F2 confirma los canales y añade requisitos de presentación. Estas precisiones no demuestran resultados del servicio ni alteran el contenido de Analysis.

Todos los requisitos descritos a continuación integran el MVP. Los criterios numéricos de calidad y el español como idioma inicial son propuestas explícitas para esta revisión, no decisiones previas atribuidas al cliente. El estado de la etapa se refleja en el encabezado y su fuente de verdad es `odiseo.settings.json`.

## Priorización del MVP

- **P0 — presentación y contacto:** explicar público, valor, diferencias y seis etapas; ofrecer WhatsApp y correo; identificar al profesional; conservar lectura, accesibilidad y contacto aun sin recursos ambientales. Incluye REQ-001 a REQ-006 y todos los NFR y BR.
- **P1 — identidad y experiencia visual de esta misma versión:** video ambiental y transiciones con profundidad 3D, REQ-007 y REQ-008. P1 ordena el trabajo después del contenido esencial; no autoriza a omitirlos de la entrega. Una eventual retirada requiere revisar el alcance.
- **Fuera del MVP:** plataforma de orquestación operable desde la página, registro o cuentas, gestión de clientes, calculadora de presupuestos, ejecución de proyectos, cobros o pagos de señas, tienda, versión bilingüe, formularios con recepción propia e integración de analítica. No se encargan estas funciones al frontend ni se presupone un backend.

La composición, la tipografía, los textos finales, la ubicación del video y la coreografía de animaciones se concretarán en Design. Architecture decidirá la solución técnica, publicación y medidas contra spam. No se fija stack, librería ni proveedor de IA.

## Requisitos funcionales y criterios de aceptación

### REQ-001 — Presentación del servicio y su público · P0

La página debe identificar a Odiseo como un servicio de orquestación humana + IA para proyectos de aplicaciones y vincular su propuesta con la necesidad de preparar mejores presupuestos y tiempos. La propuesta de valor y una acción de contacto deben aparecer antes del primer bloque de las seis etapas. Fuente: F1 y F2. Historia: HU-001.

**Aceptación:** al recorrer la página desde el inicio, se encuentran el nombre, el público, la propuesta y un enlace de WhatsApp antes de las etapas. El texto permite responder qué ofrece Odiseo y a quién se dirige, sin requerir conocer términos técnicos ni reproducir el video. No se exige en esta etapa que todo quepa en una primera pantalla.

### REQ-002 — Explicación de los aportes del método · P0

El contenido debe cubrir: rumbo y alcance acordados; entregables revisables; contexto documentado para cada tarea; control de cambios; trazabilidad; continuidad del conocimiento; revisión y responsabilidad profesional. Debe relacionar estos aportes con estimaciones y comunicación de avances, usando lenguaje de negocio. Fuente: F1 y F2. Historia: HU-002.

**Aceptación:** una revisión editorial identifica los siete aportes en el texto, aunque puedan agruparse. Se explica que las decisiones alimentan el trabajo posterior y que un cambio obliga a revisar sus dependencias. Se distingue entre una capacidad del método y un beneficio todavía por medir; no se afirma ahorro demostrado de tiempo, dinero o tokens.

### REQ-003 — Recorrido de las seis etapas · P0

Se deben presentar bloques apilados verticalmente, en este orden: Analysis, Requirements, Design, Architecture, Specification y Delivery. Cada bloque debe explicar brevemente su propósito, qué se define, qué entregable queda y qué revisa el profesional. Fuente: F1, F2 y organización metodológica del proyecto (F3). Historias: HU-002 y HU-003.

**Aceptación:** existen seis bloques identificables y en el orden indicado, con los cuatro aspectos cubiertos. La explicación puede usar equivalentes en español y debe ser comprensible para el público objetivo. Se describen los resultados así:

- **Analysis:** necesidad, público, valor y alcance; documento de análisis revisado para acordar el rumbo.
- **Requirements:** capacidades, reglas, prioridades y aceptación; documento de requisitos revisado para acordar qué debe cumplirse.
- **Design:** estructura, identidad, contenido e interacción; documento de diseño y apoyos visuales cuando correspondan, revisados para comprobar coherencia y usabilidad.
- **Architecture:** decisiones técnicas y límites; documento de arquitectura revisado para evaluar viabilidad y correspondencia con lo acordado.
- **Specification:** instrucciones implementables y verificables; especificación revisada para comprobar que permite ejecutar el trabajo sin sustituir las decisiones aprobadas.
- **Delivery:** resultado implementado, comprobaciones y limitaciones; documento de entrega con evidencia, revisado antes de aceptar el resultado.

La página debe aclarar que la implementación y sus verificaciones ocurren entre la especificación aprobada y la entrega. Los entregables pueden apoyar hitos comerciales acordados, pero el método no cobra ni factura automáticamente.

### REQ-004 — Contacto principal por WhatsApp · P0

La acción principal debe combinar un icono de WhatsApp con texto explícito, por ejemplo «Conversemos sobre tu proyecto», y abrir una conversación con el número público confirmado por Ricardo. Fuente: F1 y F2. Historia: HU-004.

**Aceptación:** el enlace aparece antes de las etapas, tiene un nombre accesible que comunica la acción y puede activarse por teclado y por toque. En móvil y escritorio conduce al destinatario acordado mediante las opciones que ofrece WhatsApp. No exige una cuenta en Odiseo ni envía un mensaje sin intervención del visitante. La prueba verifica el enlace y destinatario sin enviar consultas reales. La falta de la aplicación no debe impedir encontrar el correo alternativo. El número está pendiente; un destino ficticio no satisface el requisito.

### REQ-005 — Correo como alternativa · P0

La página debe ofrecer una dirección de correo pública confirmada, identificable como alternativa a WhatsApp, con medidas proporcionadas para reducir exposición a spam. Fuente: F1 y F2. Historia: HU-004.

**Aceptación:** el visitante encuentra la alternativa en el área de contacto y puede conocer y copiar la dirección y abrir su cliente de correo. Esto sigue siendo posible por teclado y con lector de pantalla, sin resolver un desafío visual. Architecture documentará la medida elegida y su limitación; se verificará que funciona sin impedir el contacto. No se promete eliminar spam ni se considera que una dirección visible pueda mantenerse secreta.

### REQ-006 — Identidad y respaldo profesional al pie · P0

El pie debe incluir una fotografía circular de Ricardo Castillo, su nombre, la atribución «by Ricardo Castillo», una frase que explique su intervención profesional y enlaces a su web y a su perfil de LinkedIn. Fuente: F1 y F2. Historia: HU-005.

**Aceptación:** se observan todos los elementos; una frase como «Método y revisión profesional por Ricardo Castillo» describe su responsabilidad. Los enlaces se identifican por su destino y conducen a `https://www.ricardocastillo.com` y al LinkedIn confirmado: `https://www.linkedin.com/in/ricardocastillo-dev/`, respectivamente. La fotografía se encuentra en /docs del stage de analysis.

### REQ-007 — Video ambiental y alternativa estática · P1

El video debe expresar la metáfora descrita en F2: un guerrero avanza hacia la cámara y se funde en el logo. Su función es estética; el contenido comercial permanece independiente. Debe contar con una imagen alternativa coherente con la identidad. Fuente: F2. Historia: HU-006.

**Aceptación:** con el recurso definitivo se comprueba la secuencia, la independencia de los textos y del logo. Si hay reproducción automática, existe un control accesible para pausar y reanudar, con estado comprensible. Con reproducción bloqueada, error de carga o movimiento reducido, aparece la alternativa estática y se conservan contenido y contacto. No se requiere autoplay para completar el recorrido. No se acepta como cumplimiento un archivo PNG tratado como video. El video puede aparece en el bloque principal como contenido o bien, como recurso estético en forma de background con opacidad, esto será determinado una vez quede aprobado el diseño.

**Disponibilidad:** F2 declara que hay un MP4 en Analysis; `logo-video.png` se encuentra en /docs del stage de analysis.

### REQ-008 — Transiciones con profundidad perceptible · P1

El recorrido debe incorporar transiciones sutiles con perspectiva, planos a distintas profundidades y movimientos relativos; un cambio de opacidad aislado no cumple este requisito. Parallax es una posibilidad, no una decisión técnica. Fuente: F2. Historia: HU-006.

**Aceptación:** la propuesta de Design identifica los bloques afectados y muestra el comportamiento de profundidad para su revisión humana. La implementación coincide con ese comportamiento y mantiene el orden de lectura, el desplazamiento y las acciones utilizables. Con movimiento reducido se ofrece una presentación estable, sin parallax ni desplazamientos decorativos, con el mismo contenido. No se exige una interacción 3D para acceder a información o contacto.

## Requisitos no funcionales

Los siguientes criterios convierten «legible», «accesible» y «ágil» en condiciones comprobables. Los umbrales y la matriz de prueba son propuestas de este documento para revisión humana.

### NFR-001 — Adaptación y legibilidad · P0

La página debe funcionar en móvil y escritorio sin pérdida de contenido ni superposición de controles. **Aceptación:** comprobar anchos de 320, 390, 768 y 1440 píxeles CSS, ampliación de texto al 200 % y lectura a 320 píxeles CSS sin desplazamiento horizontal. Las imágenes y el video se ajustan al contenedor; la alternativa estática conserva la identidad. Fuentes: F2 y referencia de accesibilidad F4.

### NFR-002 — Accesibilidad del contenido y los controles · P0

**Aceptación:** verificar contraste mínimo de texto de 4,5:1, o 3:1 para texto grande según WCAG; contraste de controles y foco de 3:1 respecto a colores adyacentes cuando corresponda; orden semántico de encabezados; alternativas de imágenes informativas; y ausencia de contenido esencial solo en imágenes. Todo control se opera con teclado, sin trampas, con foco visible y no oculto. En una comprobación con lector de pantalla se reconocen las secciones, enlaces y estados del video. Un control solo con icono tiene nombre accesible. Estos controles se basan en criterios de [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (F4); su cumplimiento aislado no autoriza a declarar conformidad integral.

### NFR-003 — Movimiento y disponibilidad sin efectos · P0

**Aceptación:** al activar la preferencia del sistema de movimiento reducido antes de cargar la página, el video automático se sustituye por imagen y se desactivan movimientos decorativos de profundidad. No hay destellos rápidos. Al bloquear por separado video, imágenes ambientales y ejecución de efectos, permanecen legibles la propuesta, las seis etapas, la identidad textual y los contactos. La carga de recursos no interpone una pantalla que impida leer o contactar. Fuentes: F2; controles de movimiento y pausa de F4.

### NFR-004 — Carga y respuesta · P0

**Aceptación propuesta de laboratorio:** mediana de tres cargas sin caché por perfil, con Lighthouse en perfiles móvil y escritorio predeterminados, LCP ≤ 2,5 s y CLS ≤ 0,1. Registrar URL de prueba, equipo, versiones de navegador y herramienta, configuración y los tres resultados; usar la misma configuración para comparar cambios. La propuesta y el contacto deben estar disponibles antes de terminar de descargar el video: comprobarlo bloqueando su solicitud. Los recursos no deben provocar saltos que desplacen una acción al activarla.

Los límites de LCP y CLS toman como referencia [Web Vitals](https://web.dev/articles/vitals) (F5); la mediana de laboratorio es una condición propuesta para este proyecto, no una medición de usuarios reales. No se declara haber alcanzado Core Web Vitals con estas pruebas. La fluidez se revisará además recorriendo la página y activando controles en los dispositivos de NFR-006; no se aceptan bloqueos que impidan desplazarse, pausar o contactar. El protocolo de dispositivos se concretará en Specification antes de implementar; no se impone una librería ni una puntuación global como sustituto de estas verificaciones.

### NFR-005 — Publicación y privacidad proporcionadas · P0

El destino requerido es `odiseo.ricardocastillo.com`. **Aceptación:** una vez publicada, la página responde en ese dominio con HTTPS sin advertencias de certificado, carga sus recursos correctamente y conserva los contactos. La propiedad del dominio y el acceso de publicación deben comprobarse en Architecture, sin darlos por disponibles aquí. Fuentes: F2; HTTPS es un criterio de calidad propuesto en esta revisión.

El MVP propone servir los recursos ambientales sin incorporar rastreo ni captación propia de datos. Los enlaces identifican WhatsApp, correo, LinkedIn y web profesional antes de salir a esos servicios. No se incluyen claves ni credenciales en archivos públicos. Cualquier futura integración que recoja datos requiere revisar alcance y condiciones antes de incorporarla. Se verifican solicitudes de red y archivos publicados; no se exige añadir un banner sin una integración que lo justifique.

### NFR-006 — Compatibilidad del recorrido esencial · P0

**Aceptación propuesta:** comprobar lectura completa, contactos, controles de video y alternativa estática en Chrome, Firefox y Safari de escritorio, y Safari en iOS y Chrome en Android, con versiones estables disponibles al verificar y registradas en la evidencia. La emulación de tamaños por sí sola no acredita la revisión en los navegadores móviles. Si un navegador no permite video automático o efectos de profundidad, se acepta la presentación simplificada siempre que satisfaga NFR-003. Fuente: adaptación de F2; matriz propuesta para revisión.

## Reglas de negocio

- **BR-001 — Afirmaciones sustentables.** Calidad, eficiencia y mejora de tiempos son objetivos del método. Reducción de retrabajo, ahorro de tokens y plazos más previsibles se presentan como beneficios por validar, sin porcentajes, garantías, exclusividad, testimonios ni casos inventados. Verificar todo texto público contra F1 y F2 antes de entregarlo.
- **BR-002 — Responsabilidad humana.** El profesional revisa, pide correcciones y acepta los resultados de la IA. Describir la progresión sobre decisiones revisadas y la revisión del trabajo afectado por cambios; no atribuir a la IA la aprobación humana. Se verifica en REQ-002 y REQ-003.
- **BR-003 — Recorrido comercial externo.** La conversación comienza por WhatsApp; el seguimiento formal por correo y una demostración posterior del orquestador pertenecen al proceso comercial del profesional. La página facilita los contactos, sin automatizar ese seguimiento ni afirmar que ya ocurrió. Se verifica en REQ-004 y REQ-005.
- **BR-004 — Seña del servicio.** F1 fija como meta comercial contratar el servicio con una seña del 20 % antes de comenzar el trabajo contratado. Esa condición no implica cobrar desde esta página ni exige mostrar el porcentaje públicamente. Cualquier texto comercial sobre la seña deberá ser confirmado por Ricardo; no se inventan precio, moneda ni condiciones de devolución.
- **BR-005 — Disponibilidad y evidencia del piloto.** La onepage es el primer piloto y debe estar terminada y revisada antes de presentar el servicio como lanzado. No afirmar cartera de clientes, eficacia medida ni plataforma de autoservicio disponible. El CTA invita a conversar. Se verifica con revisión editorial y humana de la entrega.
- **BR-006 — Identidad y recursos.** Usar la identidad de Odiseo y recursos propios o autorizados. El español es el idioma inicial propuesto; el lema de marca «On board the journey» no obliga a una versión inglesa. No sustituir video, logo o retrato por recursos no acordados. Verificar inventario y correspondencia con el diseño revisado. Fuentes: F1 y F2.

## Historias de usuario y trazabilidad

- **HU-001:** como empresario con proyectos de aplicaciones, quiero entender para quién es Odiseo y qué aporta a mis presupuestos y tiempos para decidir si vale la pena conversar. Cubre REQ-001 y REQ-002; aceptación mediante sus criterios y BR-001.
- **HU-002:** como empresario, quiero conocer cómo se documentan decisiones, se revisan entregables y se gestionan cambios para evaluar el método aplicado a mis proyectos. Cubre REQ-002 y REQ-003; aceptación con sus criterios y BR-002.
- **HU-003:** como empresario, quiero saber qué queda al terminar cada etapa y cuándo se revisa para entender los avances que podría comunicar a mi cliente. Cubre REQ-003; aceptación con sus seis bloques y la distinción entre especificación, implementación y entrega.
- **HU-004:** como visitante interesado, quiero iniciar una conversación por WhatsApp o usar correo para consultar por un proyecto. Cubre REQ-004 y REQ-005; aceptación con destinatarios confirmados, teclado y alternativa disponible, conforme a BR-003.
- **HU-005:** como visitante, quiero identificar al profesional responsable y consultar sus perfiles para evaluar su respaldo. Cubre REQ-006; aceptación con identidad y enlaces verificados, conforme a BR-006.
- **HU-006:** como visitante desde móvil o escritorio, incluso con movimiento reducido, quiero recorrer una presentación con identidad visual sin perder información ni acceso al contacto. Cubre REQ-007, REQ-008 y NFR-001 a NFR-006; aceptación con reproducción, pausa, profundidad, alternativa estática y verificaciones de calidad.

La fuente de cada requisito y la historia asociada se indican junto a su definición. Las historias no añaden funciones fuera de esos requisitos. BR-001 a BR-006 son condiciones transversales de revisión del contenido y del alcance.

## Verificación del MVP y métricas de negocio

La aceptación de la página requiere cumplir los ocho REQ, los seis NFR y las seis BR, con revisión humana del contenido y del comportamiento visual. Las comprobaciones de enlaces no requieren enviar mensajes ni realizar pagos. Design debe dar respuesta a la estructura, identidad, accesibilidad y profundidad; Specification deberá conservar los identificadores y concretar los casos de prueba. La evidencia real de la implementación corresponde a Delivery, en su carpeta `docs/`; este documento no declara pruebas ejecutadas sobre una página todavía no construida.

Comprensión, relevancia percibida, consultas y contratación son mediciones de negocio propuestas en F1. La muestra, el período y las metas de comprensión y conversión siguen sin definirse; no bloquean la documentación de este MVP ni habilitan una integración de analítica. La seña del 20 % describe una meta comercial y no una tasa de conversión. Demostrar mejoras del servicio requiere medir proyectos comparables, independientemente de aceptar esta página.

## Decisiones pendientes, supuestos y riesgos

- **D-001 — Contactos públicos:** faltan número de WhatsApp con código de país, correo y URL de LinkedIn. Puede diseñarse su ubicación; deben confirmarse antes de cerrar enlaces en Specification y comprobarse antes de publicar. No usar datos de ejemplo en producción.
Decisión sobre esto: email: abcdise@gmail.com, LinkedIn: https://www.linkedin.com/in/ricardocastillo-dev/, WP: +598 98305205

- **D-002 — Recursos de identidad:** falta localizar o aportar el MP4 y la fotografía de Ricardo. Design debe revisar el video, retrato, logo y la imagen alternativa. El logo y la paleta se referencian desde Analysis sin duplicarlos. La ausencia del MP4 no elimina REQ-007; impide verificarlo hasta disponer del recurso.
Decisión sobre esto: Foto de Ricardo: [foto-perfil.jpeg](../01-analysis/docs/foto-perfil.jpeg), Video: [video-ia-odiseo.mp4](../01-analysis/docs/video-ia-odiseo.mp4), Logo: [odiseo-final.png](../01-analysis/docs/odiseo-final.png), Place Holder para el video: [placeholder.png](../01-analysis/docs/placeholder.png), Paleta de colores: [paleta-de-colores.jpeg](../01-analysis/docs/paleta-de-colores.jpeg).

- **D-003 — Idioma y umbrales propuestos:** revisar el español inicial, los criterios de accesibilidad, el protocolo de rendimiento y la matriz de navegadores antes de aprobar este documento. Son propuestas proporcionadas a una onepage; no resultados ni acuerdos previos.
Decisión sobre esto: La one page será en español y hasta no ser la versión final, no se pedirá crear la versión en inglés, pero se debe contemplar en la arquitectura o especificación, que los textos deberán estar en fuentes independientes y dinámicas para que se pueda realizar fácilmente una traducción y no dentro del propio HTML de la página de forma estática.

- **D-004 — Movimiento y rendimiento:** el peso del video y los efectos 3D pueden competir con carga, legibilidad y comodidad. Design debe definir un comportamiento revisable y su versión simplificada; Architecture debe comprobar su viabilidad contra NFR-003 y NFR-004. Reducir efectos por accesibilidad está previsto; retirarlos del alcance general requiere revisar el contrato.
Decisión sobre esto: Por eso la página deberá tener progressive enhancement y graceful degradation para facilitar la accesibilidad y usabilidad de cualquier usuario. Pero no escatimar impacto visual para quienes sí tienen acceso a los recursos.

- **D-005 — Dominio y protección contra spam:** confirmar acceso al subdominio y mecanismo de publicación en Architecture; elegir allí una medida contra spam que respete REQ-005. No se presume control de DNS, hosting ni una protección infalible.
Decisión sobre esto: La página tendrá acceso desde el subdominio odiseo.ricardocastillo.com

- **D-006 — Contenido final y referencias:** Design concretará textos, composición y referencias de ritmo visual. F2 menciona One Page Love como inspiración; no se ha seleccionado ni evaluado una página concreta y no se convierte su contenido en requisito. Se conserva la atribución de F1 junto con la frase profesional pedida en F2, sin tratarlas como alternativas excluyentes.
Decisión sobre esto: https://typewave.blendmodes.com/ es un buen ejemplo.

Estos pendientes permiten consolidar el contrato y preparar su revisión; no equivalen a aprobaciones ni a evidencias de implementación. Cualquier decisión que cambie requisitos tras su aprobación debe seguir la invalidación y revisión de dependencias del proyecto.

## Fuentes y registro de cambios

- **F1:** [ANALYSIS.md, versión 0.3.1](../01-analysis/ANALYSIS.md), documento madre de entrada; su versión 0.3.0 estuvo aprobada antes del renombre. El contenido actual está invalidado y requiere revisión; cubre público, necesidad, propuesta, límites, responsabilidad y precisiones comerciales. La aprobación previa no aporta por sí sola mediciones de eficacia.
- **F2:** [Notes.md](docs/Notes.md), material original de Requirements; recorrido vertical, contacto, dominio, seis etapas, video, profundidad 3D, adaptación e identidad profesional.
- **F3:** [README.md](../../README.md) y configuración de etapas de `odiseo.settings.json`; alcance estático y secuencia del método. No son evidencia de mercado ni una elección de stack.
- **F4:** [WCAG 2.2 — W3C](https://www.w3.org/TR/WCAG22/), consultada el 2026-12-05; referencia para los controles concretos de accesibilidad propuestos, sin afirmar una auditoría integral.
- **F5:** [Web Vitals — web.dev](https://web.dev/articles/vitals), consultada el 2026-12-05; referencia de umbrales de carga y estabilidad, diferenciando laboratorio y usuarios reales.
- **Recursos referenciados desde F1:** [odiseo-final.png](../01-analysis/docs/odiseo-final.png), [paleta-de-colores.jpeg](../01-analysis/docs/paleta-de-colores.jpeg) y [brief odiseo.md](../01-analysis/docs/odiseo.md). La disponibilidad de imágenes no acredita la disponibilidad del video.

- **0.2.1 — 2026-12-17:** se renombra Discovery como Analysis y se actualizan referencias y rutas de los recursos; etapa invalidada y pendiente de revisión humana.
- **0.2.0 — 2026-12-05:** consolidación desde Analysis y Notes.md; ocho requisitos funcionales, seis de calidad, seis reglas de negocio e historias trazables con criterios de aceptación. Priorización del MVP, propuestas de calidad y pendientes de contacto y recursos explícitos. Retiro del marcador de plantilla tras revisión documental.
- **0.1.0:** plantilla inicial.
