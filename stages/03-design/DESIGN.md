---
project: odiseo-project
stage: design
status: approved
version: 0.7.0
workflow_version: 1.0.0
---

# DESIGN

## Propósito y alcance del brief

Documentar la propuesta visual de la onepage de Odiseo para empresas que desarrollan aplicaciones para sus clientes y emprendedores que desean desarrollar aplicaciones de vanguardia. El visitante debe entender cómo la orquestación humana + IA organiza el proyecto, aporta bases para presupuestar y planificar tiempos, y permite comprar el pack Cerebro o conversar sobre un proyecto.

Este documento describe la composición, los mensajes y los comportamientos visuales representados en [prototipo-desktop-art-director-v9.png](docs/prototipo-desktop-art-director-v9.png), versión desktop preparada para revisión. Las adaptaciones de ancho se representan en [prototipo-tablet-art-director-v9.png](docs/prototipo-tablet-art-director-v9.png) y [prototipo-mobile-art-director-v9.png](docs/prototipo-mobile-art-director-v9.png). La entrada contractual es [REQUIREMENTS.md, versión 0.2.1](../02-requirements/REQUIREMENTS.md), complementada por [ANALYSIS.md, versión 0.3.1](../01-analysis/ANALYSIS.md). Se conservan el alcance y los identificadores de requisitos aprobados. La proporción áurea orienta el sistema dimensional, sin sustituir requisitos de legibilidad, accesibilidad ni proporción de los recursos. Los PNG son artefactos visuales, no una implementación funcional.

El entregable documental es este archivo, acompañado por los prototipos visuales PNG guardados en `docs/`. El documento integra estructura, contenido, identidad, recursos, estados, adaptación y criterios de revisión. No se elige stack, librería, hosting ni proveedor de IA. No se diseñan registro, panel del orquestador, calculadora, pago en línea, formularios de captación, analítica o versión inglesa. La seña del 20 % queda en el proceso comercial externo y no se publica en esta propuesta. El botón «Comprar Cerebro» comunica la acción comercial prevista, sin simular un flujo de pago en el prototipo.

## Entradas, decisiones y discrepancias resueltas

- **Hechos de la entrada aprobada:** página en español; WhatsApp y correo como canales de consulta; seis etapas verticales; video ambiental; profundidad visual; adaptación con mejora progresiva y degradación funcional; responsabilidad profesional identificada. La futura traducción debe poder prepararse desde fuentes de contenido independientes, sin exigir cambiar el idioma en este MVP.
- **Contactos concretados en D-001 de Requirements:** WhatsApp `+598 98305205`, correo `abcdise@gmail.com`, LinkedIn `https://www.linkedin.com/in/ricardocastillo-dev/`. Esas respuestas posteriores resuelven los párrafos anteriores que todavía dicen «pendiente». No se alteró el documento aprobado.
- **Rutas reales:** el retrato es `foto-perfil.jpeg` y la paleta `paleta-de-colores.jpeg`; las menciones a `.jpg` en D-002 son discrepancias de extensión. Las rutas relativas válidas están en el inventario de este documento.
- **Variantes de marca:** NOTES.md identifica la composición horizontal para el header. Los archivos definitivos `logo-iso-small.svg` y `odiseo-final.svg` están disponibles localmente y son los recursos maestros de marca; los PNG quedan como antecedentes visuales. Preservar vectores, proporciones y colores originales, verificando contraste con el fondo elegido.
- **Decisiones reflejadas en los prototipos:** marca horizontal en el header; menú principal centrado; CTA «Comprar Cerebro»; hero de dos columnas sobre video de fondo a todo el ancho; titulares en blanco; seis etapas precedidas por una banda de navegación con iconos; alternancia de superficies azul marino y verde agua; sección «Cerebro» con precio y acción de compra; bloque unificado de contacto y auditor; menú final centrado. En tablet se conservan las columnas cuando permiten lectura cómoda. En móvil los contenidos pasan a una secuencia vertical y las tarjetas se reagrupan en dos columnas cuando el texto lo admite. Inter Tight se usa en la composición.
- **Supuestos de trabajo:** la consulta parte de un proyecto de la cartera del visitante; basta explicar el servicio sin enseñar una interfaz operable del orquestador. La compra del Cerebro y la contratación del servicio de auditoría son modalidades distintas. No se presupone equipo, cartera de clientes propia, eficacia medida ni disponibilidad pública de una plataforma.
- **Diferencias que requieren resolución antes de implementar:** el diseño incorpora la sección Cerebro y el precio U$S 500, elementos que no aparecen en REQUIREMENTS.md 0.2.1. El CTA «Veamos a tu proyecto» reemplaza el texto de acción de REQ-004 y el botón del hero no muestra el icono de WhatsApp solicitado por ese requisito. Se documentan aquí para reflejar el PNG final; no modifican silenciosamente el contrato aprobado de Requirements.

## Dirección visual y uso de referencias

La propuesta combina una identidad clásica asociada al viaje con lectura contemporánea: familia Inter Tight en títulos y cuerpo, fondos azul marino y crema, numeración amplia y el paisaje del video. El casco acompaña la marca. Las decisiones, los entregables y la persona responsable sostienen la explicación comercial. Se prioriza una jerarquía clara y espacio entre bloques, con presencia fuerte en el hero y en el recorrido de las etapas.

Referencias aportadas en [NOTES.md](docs/NOTES.md), consultadas el 2026-12-08:

- **[Typewave](https://typewave.blendmodes.com/):** se pudo consultar su estructura textual: promesa inicial, acción principal, recorrido numerado y explicación por bloques. Se toma como guía para la jerarquía del hero y el ritmo explicativo de las etapas. No se adopta su contenido comercial, compra, planes ni plugin; no hace falta adquirirlo para usar las tipografías locales.
- **[Tara](https://tara.com/):** se pudo consultar una estructura de propuesta breve, secciones de capacidades y reiteración de la acción al cierre. Se toma como guía de síntesis inicial y cierre de contacto. No se trasladan productos financieros, formularios, premios ni marcas asociadas.
- **[Heroicons — biblioteca](https://www.figma.com/design/Pa1ubwYaBc4NINQa2qVSmz/Heroicons--Community-?node-id=0-1):** fuente vectorial indicada por Ricardo el 2026-12-09 para transferir los iconos de interfaz al futuro diseño. La consulta de metadatos de la página `Icons` confirmó componentes `heroicons-outline`, `heroicons-solid`, `heroicons-mini` y `heroicons-micro`. Al crear el diseño, reutilizar o importar los componentes seleccionados conservando sus vectores editables y registrar su procedencia. Esta consulta acredita estructura, no una revisión visual de cada icono ni su licencia. El icono de marca de WhatsApp mantiene una fuente independiente. La URL anterior [heroicons.dev](https://heroicons.dev/) queda como referencia secundaria; su consulta textual del 2026-12-08 no devolvió contenido legible.

La consulta de Typewave y Tara no incluyó una inspección visual interactiva de esas páginas: no se les atribuyen colores, composición exacta, efectos 3D ni animaciones observadas. La dirección visual y la coreografía de Odiseo son propuestas propias para revisión. Al generar el diseño, revisar visualmente esas referencias cuando estén disponibles y registrar cualquier ajuste sin copiar recursos ajenos.

## Estructura, navegación y flujos

Una sola página con lectura y desplazamiento vertical naturales. Orden continuo: header → presentación → aportes del método → banda de navegación de seis etapas → recorrido de seis etapas, con un bloque de ejecución entre Specification y Delivery → Cerebro → contacto y auditor en un único bloque → menú de pie. Ninguna sección esencial depende de un carrusel, pestaña, acordeón o animación para aparecer.

### S-00 — Header

Fondo blanco. Logo horizontal a la izquierda enlazado a `#inicio`; nombre accesible «Odiseo, inicio». En el centro, enlaces «Método» → `#metodo`, «Etapas» → `#etapas`, «Cerebro» → `#cerebro` y «Contacto» → `#contacto`. A la derecha, botón oscuro «Comprar Cerebro» con flecha a la derecha. La etiqueta del botón queda centrada en el espacio entre el borde izquierdo y la flecha. El primer elemento de teclado es «Saltar al contenido», visible al recibir foco.

El logo se mantiene en su proporción original y centrado verticalmente dentro del header. Menú y botón también se alinean verticalmente al centro. En móvil y tablet se adapta la navegación a filas o menú compacto según el prototipo correspondiente, manteniendo visibles las cuatro secciones y la acción de compra. El nombre accesible identifica la marca; conservar área de respeto y evitar alturas que deformen el SVG.

En desktop el header permanece en el flujo según el prototipo final. En mobile y tablet se conserva el comportamiento mostrado en sus prototipos y se evita tapar secciones o foco. Los enlaces ancla llevan al encabezado correspondiente y conservan una posición de lectura útil para teclado; no se fuerza desplazamiento suave con movimiento reducido.

### S-01 — Presentación · `#inicio`

Video como fondo a todo el ancho del hero, con tratamiento oscuro uniforme para sostener el contraste. El contenido se distribuye en dos columnas sobre el paisaje. En la izquierda, antetítulo centrado y titular blanco grande. En la derecha, el texto dirigido a empresas que desarrollan aplicaciones para sus clientes y a emprendedores que desean desarrollar aplicaciones de vanguardia, seguido por el CTA «Veamos a tu proyecto». El botón claro usa texto azul marino y flecha; su texto se centra en el espacio entre el borde izquierdo y la flecha. El beneficio concreto de acordar alcance, fundamentar presupuestos y planificar tiempos acompaña al titular. En móvil, titular, explicación y CTA se redistribuyen en lectura vertical sin superponerse.

- Antetítulo: «Orquestación humana + IA para proyectos de aplicaciones».
- H1: «Un rumbo claro para tus proyectos de aplicaciones».
- Beneficio: «Acordá el alcance, fundamentá presupuestos y planificá tiempos con claridad».
- Texto de la columna derecha: «Para empresas que desarrollan aplicaciones para sus clientes o para emprendedores que desean desarrollar aplicaciones de vanguardia. Odiseo organiza el proceso con IA en etapas conectadas y revisadas por un profesional».
- CTA: «Veamos a tu proyecto».

El paisaje y el video ocupan el ancho del hero como background. No se coloca una segunda marca de agua grande atravesando las columnas. El título y los textos permanecen legibles con el tratamiento de contraste definido en M-01. La imagen final no muestra un control de reproducción.

### S-02 — Aportes del método · `#metodo`

Sección crema con H2 «Decisiones claras para presupuestar y avanzar». Introducción: «Cada decisión documentada alimenta el siguiente paso. Cuando algo cambia, se revisa el trabajo afectado antes de continuar».

Siete bloques breves, con título y párrafo siempre visibles, cada uno acompañado de un icono. En escritorio se distribuyen en dos columnas, conservando el orden de lectura; el último ocupa el ancho disponible. En móvil forman una columna. Divisores y espacio separan los bloques, sin una línea vertical central entre columnas. Destacar visualmente «Entregables revisables» y «Responsabilidad profesional» mediante jerarquía tipográfica, manteniendo los demás aportes legibles y secundarios.

1. **Un rumbo acordado.** «Definimos objetivos, alcance y criterios para explicar qué se va a construir y sobre qué bases se estima».
2. **Entregables revisables.** «Cada etapa deja un resultado que el profesional revisa antes de avanzar. Eso permite comunicar avances concretos al cliente».
3. **Contexto para cada tarea.** «Las decisiones acordadas acompañan el trabajo siguiente, para trabajar sobre una base compartida».
4. **Cambios con contexto.** «Si cambia una decisión, se identifica el trabajo dependiente que requiere revisión y se evalúa su efecto en el alcance y las estimaciones».
5. **Trazabilidad.** «Lo solicitado se relaciona con lo planificado, implementado y verificado, para explicar qué atiende cada trabajo y con qué evidencia».
6. **Continuidad del conocimiento.** «El conocimiento queda documentado en archivos del proyecto para poder retomarlo sin depender solo de una conversación».
7. **Responsabilidad profesional.** «Una persona revisa los resultados de la IA, pide correcciones y acepta los entregables».

### S-03 — Recorrido de etapas · `#etapas`

Antes de las etapas aparece una banda de poca altura con los seis nombres en línea horizontal, cada uno precedido por un icono relacionado con su concepto. La banda funciona como índice visual y sus rótulos podrán animarse al implementar, sin depender de esa animación para identificarlos. En pantallas estrechas, se reorganiza sin perder el orden ni generar desplazamiento horizontal obligatorio.

H2 «Seis etapas, con revisión profesional». Introducción: «El contexto de una etapa alimenta la siguiente. Cada entregable se revisa antes de avanzar; si una decisión cambia, se vuelve sobre el trabajo afectado».

Seis bloques apilados en orden fijo, con número 01–06, nombre metodológico, subtítulo español y cuatro campos visibles. En escritorio, número y título se ubican a la izquierda y los cuatro campos se organizan en dos columnas a la derecha. Las superficies alternan azul marino y verde agua. Las etapas 02, 04 y 06 usan fondo `#7CA2A6`, texto azul marino y números oscuros. Las demás conservan fondo azul marino, texto claro y numerales verde agua. Los puntos decorativos preceden a los números y se alinean con su base. No hay líneas verticales junto a los bloques inferiores de propósito/definición. En móvil, contenido en una columna. No comunicar un porcentaje de avance real ni una etapa «aprobada» del proyecto del visitante.

#### E-01 — Analysis · Acordar el rumbo

- **Propósito:** «Entender la necesidad de negocio antes de proponer una solución».
- **Qué se define:** «Público, problema, propuesta de valor, objetivos y límites del proyecto».
- **Qué queda:** «Un documento de descubrimiento que reúne el rumbo acordado».
- **Revisión profesional:** «Comprobar que necesidad, público y alcance reflejan lo conversado».

#### E-02 — Requirements · Precisar lo que debe cumplirse

- **Propósito:** «Convertir la necesidad en condiciones claras para el proyecto».
- **Qué se define:** «Capacidades, reglas, prioridades y criterios de aceptación».
- **Qué queda:** «Un documento de requisitos que permite revisar qué debe cumplirse».
- **Revisión profesional:** «Comprobar que los requisitos son comprensibles, coherentes y verificables».

#### E-03 — Design · Dar forma a la experiencia

- **Propósito:** «Definir cómo se entiende, se recorre y se utiliza la propuesta».
- **Qué se define:** «Estructura, identidad visual, contenidos, interacciones y adaptación».
- **Qué queda:** «Un documento de diseño y apoyos visuales cuando correspondan».
- **Revisión profesional:** «Comprobar coherencia con los requisitos, claridad y usabilidad».

#### E-04 — Architecture · Acordar una base viable

- **Propósito:** «Definir cómo se sostendrá técnicamente lo acordado».
- **Qué se define:** «Decisiones técnicas, organización, límites y condiciones de operación».
- **Qué queda:** «Un documento de arquitectura con decisiones y sus razones».
- **Revisión profesional:** «Evaluar viabilidad y correspondencia con requisitos y diseño».

#### E-05 — Specification · Preparar la ejecución

- **Propósito:** «Dejar instrucciones suficientes para construir y verificar».
- **Qué se define:** «Comportamientos, tareas y condiciones de aceptación implementables».
- **Qué queda:** «Una especificación que conecta las decisiones aprobadas con el trabajo a ejecutar».
- **Revisión profesional:** «Comprobar que se puede implementar sin sustituir ni improvisar las decisiones acordadas».

#### X-01 — Del contexto a la ejecución · `#ejecucion`

Bloque explicativo propio y visible entre E-05 y E-06, dentro del recorrido. Lleva el título «Del contexto a la ejecución» y un tratamiento visual distinguible, sin numeración de etapa: se conservan los seis stages metodológicos. La línea del viaje continúa por este bloque hasta Delivery.

Texto principal propuesto: «Odiseo utiliza las decisiones y especificaciones aprobadas para orientar las tareas de desarrollo con IA. La planificación, la implementación, las pruebas y la revisión siguen un flujo con controles y aprobación profesional».

Cuatro tareas presentadas con títulos y descripciones breves, siempre visibles:

- **Planificar:** «Preparar un plan de implementación a partir de la especificación y someterlo a revisión profesional antes de implementar».
- **Implementar:** «Desarrollar las funcionalidades del plan aprobado, conservando su relación con los requisitos».
- **Probar:** «Comprobar los criterios de aceptación y registrar los resultados, incluidos los problemas encontrados».
- **Revisar y corregir:** «Contrastar los cambios con lo acordado, atender los hallazgos y preparar la evidencia para la aceptación profesional».

Detalle técnico breve, subordinado a la explicación de valor: «El profesional utiliza un ejecutor de tareas por línea de comandos —el Bash de Odiseo— que coordina el proveedor de IA elegido y prepara el contexto de cada trabajo».

Esta sección tendrá una imagen representativa de la herramienta, la que será desplegada de acuerdo a la decisión de animación propuesta de acuerdo a las instrucciones.

Cierre visible: «Las skills construyen el conocimiento del proyecto. El Bash coordina su ejecución con IA. El profesional revisa y decide». La revisión humana acompaña las tareas; el dibujo no debe sugerir que solo ocurre al final. Las tareas pueden repetirse para resolver hallazgos antes de preparar Delivery, sin prometer implementación autónoma ni resultados ya verificados para un proyecto particular.

En escritorio, título y explicación pueden distribuirse en proporción 38,2 % / 61,8 %, con las cuatro tareas en una lista breve dentro de la zona de contenido. En móvil se apilan respetando el orden de lectura. Usar los tokens áureos, superficies y tipografía del sistema. Crear un componente propio para el bloque y conservar todo el texto accesible sin acordeones ni efectos de aparición obligatorios. La versión con movimiento reducido muestra el mismo contenido estable.

Es una explicación del trabajo realizado en el entorno del profesional. Las tareas se representan como contenido informativo: no hay terminal ejecutable, selector de proveedor ni botones para lanzar tareas desde la onepage. Este desarrollo editorial concreta REQ-002 y la condición de REQ-003 sobre implementación y verificaciones entre especificación y entrega; no añade funcionalidad a la página ni modifica los contratos aprobados.

#### E-06 — Delivery · Revisar el resultado

- **Propósito:** «Presentar el resultado implementado para su aceptación».
- **Qué se define:** «Qué se entrega, qué se comprobó y qué limitaciones permanecen».
- **Qué queda:** «Un documento de entrega con evidencia de las comprobaciones realizadas».
- **Revisión profesional:** «Contrastar el resultado y la evidencia con lo acordado antes de aceptarlo».

### Cerebro · `#cerebro`

Sección oscura posterior a las etapas. H2 «Cerebro» con la etiqueta «El modelo descargable». El texto explica la modalidad de compra: «El pack incluye el Cerebro y un tutorial para estudiarlo y ejecutar el método por tu cuenta. Si preferís conversar sobre tu proyecto y contratar el servicio de auditoría profesional completa con Ricardo Castillo, esa modalidad se coordina por separado y no está incluida en la descarga». La ejecución y auditoría profesional no forman parte del pack de U$S 500.

En escritorio, la descripción queda a la izquierda y el módulo comercial a la derecha. El módulo muestra «Pack descargable + tutorial», el precio «U$S 500», el texto «Invierte ahora y comienza a ganar mucho más y a corto plazo» y un botón claro «Comprar Cerebro» con flecha. El texto del botón queda centrado entre su borde izquierdo y la flecha. Debajo se enumeran cuatro componentes: «Skills del método», «Contexto del proyecto», «Orquestador Bash» y «Tutorial de uso», cada uno con una descripción breve. En móvil, el contenido se apila conservando precio, diferencia de modalidades y acción.

### S-04 — Contacto y auditor · `#contacto`

Una única sección de dos columnas sobre fondo crema reúne el contacto comercial y la identificación del auditor. A la izquierda, H2 «Conversemos sobre un proyecto de tu cartera» y el texto «Contame qué aplicación necesitás desarrollar para tu cliente y en qué punto estás. Podemos conversar sobre cómo aplicar el método a ese proyecto». Debajo del párrafo va el botón «Veamos a tu proyecto», con superficie azul marino, texto claro y flecha a la derecha. El texto queda centrado en el espacio entre el borde izquierdo y la flecha. Más abajo se muestran WhatsApp `+598 98305205` y correo `abcdise@gmail.com`.

En la columna derecha aparece la fotografía circular del auditor, el título «Auditor», la etiqueta «Método y revisión profesional», el texto «Reviso los resultados, pido correcciones y acepto entregables» y la atribución «by Ricardo Castillo». Debajo se incluyen los enlaces «Portafolio» y «LinkedIn». El retrato tiene alternativa accesible; la información profesional no se duplica en su nombre accesible.

Las columnas se apilan en móvil en orden de lectura natural. No se incluye formulario, calendario, pago, envío automático ni una acción de contratación de auditoría. No se declara disponibilidad inmediata ni se promete un tiempo de respuesta. No se agrega un botón flotante que tape el contenido en móvil.

### S-05 — Menú de pie

El pie cierra la página con una fila centrada de enlaces «Método», «Etapas», «Cerebro» y «Contacto», sobre fondo crema y sin barras divisorias. El retrato, la información profesional y los enlaces externos quedan en S-04, sin repetirse en un bloque independiente al pie.

### Flujos principales

- **F-01 — Evaluar o consultar:** inicio → propuesta → CTA «Veamos a tu proyecto» → contacto. Puede completarse sin recorrer las seis etapas ni reproducir el video.
- **F-02 — Entender el método:** inicio o ancla Método → siete aportes → Analysis a Specification → X-01 «Del contexto a la ejecución» → Delivery → contacto. Todo el contenido se lee en el flujo normal, con las seis etapas y la relación entre contexto, tareas del Bash y revisión profesional.
- **F-03 — Usar otro canal:** hero o contacto → correo visible → copiar dirección o abrir cliente. Si no se dispone de WhatsApp o de un cliente de correo configurado, la dirección sigue disponible.
- **F-04 — Conocer al auditor:** sección de contacto y auditor → «Portafolio» o «LinkedIn». El texto de cada enlace anuncia su destino.
- **F-05 — Recorrer sin movimiento:** misma estructura, contenido y contactos; imagen estática en lugar de autoplay y planos decorativos inmóviles. Ningún mensaje explica tecnologías internas al visitante.

## Contenido, destinos y microtextos

Tono cercano y profesional, en español rioplatense moderado: «conocé», «contame», «escribime». Explicar la orquestación desde las decisiones del proyecto. Conservar los seis nombres metodológicos acompañados por una explicación en español. «On board the journey» permanece como lema de marca, sin crear un selector de idioma.

Destinos de diseño tomados de Requirements y Analysis; aún no se ha realizado una prueba funcional externa:

- **WhatsApp:** `https://wa.me/59898305205`. Normaliza el número confirmado eliminando espacios y el signo `+`. Se presenta como dato de contacto en S-04. Sin mensaje preenviado; el visitante escribe y decide si envía.
- **Correo:** `mailto:abcdise@gmail.com`. Texto visible y copiable: `abcdise@gmail.com`. Se presenta en la columna de contacto de S-04.
- **Portafolio:** `https://www.ricardocastillo.com`.
- **LinkedIn:** `https://www.linkedin.com/in/ricardocastillo-dev/`.

Propuesta: abrir los destinos en el contexto habitual del navegador o de la aplicación asociada, sin forzar pestañas nuevas. La página no muestra una confirmación de «mensaje enviado» porque no conoce ese resultado. No realizar envíos reales durante las pruebas.

El prototipo visual no muestra un botón de reproducción sobre el hero. La experiencia implementada debe conservar una alternativa estática y respetar movimiento reducido. REQ-007 requiere un control accesible si el video se reproduce automáticamente. Specification deberá definir cómo cumplir ese requisito sin alterar la composición visual aprobada para revisión.

Para facilitar la futura traducción, identificar unidades de contenido por sección y función: `hero.title`, `hero.body`, `contact.primary`, `stages.analysis.purpose`, etc. Son referencias de contenido, no una elección de formato o implementación. Todos los textos públicos, nombres accesibles y mensajes deben poder mantenerse desde fuentes independientes en Architecture y Specification; deben seguir siendo capas editables. Usar texto completo para revisar saltos y expansión, sin títulos incrustados en nuevas imágenes.

## Sistema visual propuesto

### Color y contraste

Paleta de la fuente original [paleta-de-colores.jpeg](../01-analysis/docs/paleta-de-colores.jpeg). Roles propuestos:

- `brand/ink` — `#1D2C40`: fondo principal oscuro y texto sobre crema; CTA principal sobre superficie clara.
- `surface/slate` — `#364959`: planos secundarios, fondo de algunos bloques de etapa y texto secundario sobre crema.
- `accent/teal` — `#7CA2A6`: banda de navegación de etapas, fondos alternos de etapas e indicadores. En esas franjas se usa texto azul marino, con contraste comprobado.
- `surface/paper` — `#F2EDDF`: fondo de lectura y texto principal sobre azul.
- `accent/clay` — `#D9B4A7`: detalles puntuales y superficies de énfasis con texto azul oscuro.
- `surface/logo` — `#FFFFFF`: superficie propuesta del header; validar contraste y aplicación con los SVG definitivos sin atribuirles de antemano un fondo opaco.

Contrastes calculados localmente sobre colores sólidos con luminancia sRGB: crema/azul profundo **12,08:1**; crema/pizarra **7,97:1**; verde grisáceo/azul profundo **5,10:1**; arcilla/azul profundo **7,42:1**. Esas parejas sirven para texto normal. Verde grisáceo/crema da **2,37:1** y arcilla/crema **1,63:1**: no usarlos para texto o límites necesarios de controles sobre crema. Pizarra/azul profundo da **1,52:1**: una diferencia entre esas superficies no basta para reconocer un control.

Los botones son cápsulas de esquinas completamente redondeadas. En fondo oscuro usan superficie crema, texto azul profundo y flecha; en fondo claro usan superficie azul marino, texto crema y flecha. La etiqueta se alinea dentro del espacio entre el borde izquierdo y la flecha. El CTA del hero y el de Cerebro son claros sobre fondo oscuro; el CTA de contacto es azul marino sobre crema. En hover puede usarse arcilla conservando texto oscuro; en pressed, verde grisáceo con texto oscuro. El foco queda independiente del cambio de color: anillo crema en superficies oscuras y azul profundo en superficies claras, 2 px con separación de 3 px. Revisar cada combinación adyacente, incluida la separación del botón y del anillo.

Estos cálculos no verifican capturas, transparencias ni todos los estados finales. Repetir la comprobación en la propuesta generada y en implementación contra NFR-002. No superponer texto esencial al video ni reducir opacidad del texto para resolver jerarquía.

### Tipografía

Familia prescrita por NOTES.md; los archivos variables de Inter Tight están disponibles localmente en `docs/fonts/Inter_Tight/`.

- **Fuente prescrita:** Inter Tight, con alternativas `BlinkMacSystemFont`, `Segoe UI`, `Helvetica Neue`, `Arial`, `Noto Sans` y `sans-serif`, según la definición de NOTES.md. El material de referencia visual es [textos.png](docs/inspiration/textos.png). Los archivos locales son `InterTight-VariableFont_wght.ttf` y `InterTight-Italic-VariableFont_wght.ttf`. Mantener la familia y confirmar las condiciones de distribución antes de empaquetar fuentes. No sustituirla por otra familia sin revisión humana.
- **Familia y pesos propuestos:** Inter Tight para toda la interfaz, conforme a NOTES.md. Usar 500 para cuerpo y 600 para encabezados, navegación, etiquetas y CTA como punto de partida; ajustar la jerarquía con los pesos disponibles. El fallback de NOTES.md queda como alternativa si la fuente no carga.
- **Escala tipográfica:** base legible de 16 px (`font/size/0`), razón áurea φ = (1 + √5) / 2 ≈ 1,618034. Los niveles principales usan `16 × φ^n`. Para jerarquías intermedias se admiten medios pasos de esa misma razón, `font/size/k = 16 × φ^(k/2)`: 16; 20,35; 25,89; 32,93; 41,89; 53,28; 67,78; 86,21 y 109,67 px. Son resultados redondeados de una fórmula común, no incrementos independientes.
- **Asignación inicial de estilos:** H1 escritorio 67,78/86,21 px, tablet 53,28/67,78 y móvil 41,89/53,28; a 320 px puede usar 32,93/41,89 si lo requiere el ajuste. H2: 41,89/53,28, 32,93/41,89 y 25,89/32,93 respectivamente. H3: 25,89/32,93 en escritorio y 20,35/25,89 en móvil. El formato es tamaño/interlineado y ambos valores pertenecen a la escala.
- **Lectura y controles:** cuerpo de 20,35/32,93 px en escritorio y 16/25,89 en móvil; auxiliares, navegación y CTA de al menos 16/25,89. Numerales decorativos de 109,67 px en escritorio y 67,78 px en móvil, sin sustituir títulos ni nombres accesibles. Usar caja de frase, evitando mayúsculas extensas o espaciado amplio en párrafos.

Registrar tamaños, interlineados, pesos y familia como estilos y tokens exportables; verificar saltos y lectura con texto real. Las diferencias necesarias por ajuste óptico o accesibilidad se documentan como excepciones justificadas, sin crear otra escala arbitraria. Architecture concretará la carga de fuentes y el fallback en la futura web.

### Retícula, espacio y superficies

El sistema dimensional sigue la proporción áurea para relacionar anchos de composición, tamaños de componentes, márgenes, padding, separaciones y radios. Unidad espacial de 4 px, equivalente a un cuarto del tamaño tipográfico base: `space/n = 4 × φ^n`. Serie inicial, redondeada a dos decimales: 4; 6,47; 10,47; 16,94; 27,42; 44,36; 71,78; 116,14; 187,91; 304,05; 491,97; 796,02 y 1287,99 px (`space/0` a `space/12`). Conservar la fórmula y el valor exportado; cualquier redondeo óptico adicional deberá quedar registrado en el token.

- **Contenedor:** ancho máximo inicial de 1287,99 px (`space/12`). El ancho efectivo es el menor entre ese máximo y el espacio disponible después de márgenes. Márgenes mínimos propuestos: 71,78 px en escritorio, 27,42 en tablet y 16,94 en móvil, incluido el frame de 320 px. El diseño se adapta al viewport y nunca lo desborda para conservar una medida áurea.
- **Retícula y reparto:** hero en columnas 61,8 % / 38,2 % y etapas en 38,2 % / 61,8 %, calculadas sobre el ancho disponible después del gap. Gap inicial de 44,36 px en escritorio y 27,42 px en composiciones más compactas. Los aportes repetidos pueden compartir columnas iguales; se mantiene la misma familia de anchos y separaciones. En tablet o móvil se pasa a una columna cuando el contenido lo requiere.
- **Lectura:** ancho máximo inicial de párrafo de 491,97 px (`space/10`), limitado por su contenedor. Revisar aproximadamente 65 caracteres por línea con la fuente y el tamaño reales, sin forzar saltos manuales ni ampliar el ancho si empeora la lectura.
- **Espaciado vertical:** separación inicial entre secciones de 116,14 px en escritorio y 71,78 en tablet/móvil; distancia entre título y cuerpo de 16,94 o 27,42 px según jerarquía. El resto de espacios se asigna desde la serie. Los bloques crecen con el texto y el hero no recorta CTA o contenido al ampliar texto.
- **Superficies:** header blanco; hero con video de fondo y tratamiento oscuro; aportes crema; etapas alternas en azul marino y `#7CA2A6`; Cerebro azul marino; contacto y auditor juntos sobre crema; menú del pie crema. Botones en forma de cápsula. Las tarjetas de Cerebro usan superficies azul pizarra. Sombras y bordes no sustituyen el contraste suficiente.

La relación áurea guía la composición y los tamaños, sin deformar recursos ni sustituir condiciones de uso: logos e imágenes conservan su relación de aspecto; el video mantiene aproximadamente 16:9; los iconos conservan la geometría del original; los objetivos táctiles y el texto respetan los mínimos de accesibilidad. Los frames de comprobación, el grosor de foco y los parámetros de movimiento responden a su función y no se convierten artificialmente en proporciones áureas. Las excepciones se explican en las notas de los tokens semánticos pertinentes.

## Recursos y tratamiento

Inventario de recursos disponible en las rutas referenciadas. Los materiales se usan sin duplicarlos ni transformar los originales.

- **`logo-iso-small.svg` — fuente definitiva:** ubicación `stages/03-design/docs/logo-iso-small.svg`, disponible localmente. Se usará para el header, conservando la composición y el `viewBox` del vector autorizado. Área libre inicial de 16,94 px (`space/3`), revisable con la marca definitiva. Comprobar fondo, proporción y legibilidad sobre las superficies propuestas.
- **`odiseo-final.svg` — fuente definitiva:** ubicación `stages/03-design/docs/odiseo-final.svg`, disponible localmente. Logo completo con casco y lema para las aplicaciones de marca que lo requieran. Preservar el vector autorizado, su proporción y sus colores; comprobar el tratamiento del fondo en cada aplicación. No derivar un símbolo aislado mediante un recorte no revisado. El PNG existente no será el recurso maestro del diseño.
- **[placeholder.png](../01-analysis/docs/placeholder.png):** 2506 × 1424 px, paisaje de columnas con marca centrada. Imagen estática del panel ambiental; mostrar composición completa, sin texto comercial encima. No es un recurso vacío a reemplazar por una imagen genérica pese a su nombre de archivo.
- **[foto-perfil.jpeg](../01-analysis/docs/foto-perfil.jpeg):** 360 × 402 px. Retrato circular al pie, recorte de rostro revisable. Alternativa textual «Ricardo Castillo»; si la composición final considera la imagen redundante con el nombre inmediato, documentar la decisión accesible sin duplicaciones innecesarias.
- **[video-ia-odiseo.mp4](../01-analysis/docs/video-ia-odiseo.mp4):** archivo real MP4 de 2.789.569 bytes, duración leída de 8,042 s, pista visual de 1264 × 720 px a 24 fps y una pista de audio. Diseñar reproducción siempre silenciada, sin control de volumen ni dependencia del audio. Se inspeccionaron fotogramas en 0, 2, 4, 6 y 7,625 s: guerrero en primer plano al inicio, encuadre más abierto a los 2 s, fundido hacia el casco a los 4 s y marca completa en el paisaje a los 6 y 7,625 s, coherente con el poster. Esto verifica la transformación muestreada, no la dirección del movimiento ni la fluidez de una reproducción continua. Ver P-02.
- **[logo-video.png](../01-analysis/docs/logo-video.png):** 1086 × 1448 px; material adicional señalado por Requirements. No sustituye al MP4 ni se incorpora como nueva variante obligatoria en esta propuesta.
- **[paleta-de-colores.jpeg](../01-analysis/docs/paleta-de-colores.jpeg):** 1600 × 2400 px. Fuente de los cinco colores de marca; no es un background de la página.
- **Inter Tight:** familia indicada en NOTES.md. Los archivos de fuente se encuentran en `docs/fonts/Inter_Tight/`; confirmar sus condiciones de distribución antes de empaquetarlos.

Los logos SVG conservarán los colores y fondos que contenga cada original autorizado; no se presume transparencia ni se fuerza una recoloración para igualar los tokens de interfaz. Si el contraste de una aplicación exige otra versión, se revisará un recurso autorizado antes de sustituirla. La presencia local de fuentes e imágenes no acredita una auditoría de sus licencias; conservar procedencia y confirmar derechos al preparar los recursos finales.

## Video, profundidad e interacciones

### M-01 — Video ambiental del hero

El video ocupa el ancho del hero como fondo y no tiene un botón visible de reproducción en la composición. La reproducción ambiental, si se usa, es silenciosa y no condiciona la lectura del título, la explicación o el CTA. La alternativa estática aparece si el video no está disponible o se reduce el movimiento. El comportamiento final debe respetar el requisito de control accesible de REQ-007, detallado en Specification.

- **Poster y carga:** reservar el espacio y mostrar la imagen alternativa mientras el video no está listo. La carga no interpone una pantalla sobre la página ni bloquea el CTA.
- **Control:** el PNG no incluye un botón de reproducción, conforme a la decisión visual. Si se implementa reproducción automática, REQ-007 exige una forma accesible de pausar o detenerla. Specification debe resolver ese punto antes de implementar, procurando no añadir un botón prominente sobre la composición.
- **Movimiento reducido:** mostrar la alternativa estática y detener todo movimiento ambiental y decorativo.
- **Error o bloqueo:** mantener el poster, el contenido y los contactos disponibles; no solicitar al visitante instalar una aplicación ni esperar a que el recurso cargue.

El video es decorativo. La propuesta y la marca existen también en texto o recursos independientes. No colocar información de negocio exclusiva en el audio o en los fotogramas. La pista de audio original debe permanecer silenciada si se utiliza el video.

### M-02 — Profundidad en el hero y las seis etapas

La propuesta cumple el pedido de profundidad mediante perspectiva y planos decorativos con movimiento relativo. No basta una transición de opacidad. Parámetros iniciales para revisar, no una selección de tecnología:

- **Hero:** el video cubre el fondo del bloque. El titular y las acciones permanecen frontales, sin giro tipográfico en el prototipo final. Cualquier movimiento de los planos del paisaje mantiene legibles y estables las dos columnas de contenido.
- **Cada etapa E-01 a E-06:** plano posterior con la línea del recorrido a −48 px, placa decorativa a 0 y numeral a +24 px. Perspectiva orientativa de 1000 px. Al entrar desde el borde inferior, la placa pasa de una inclinación de 4° y desplazamiento vertical de 24 px a 0°/0 px; el plano posterior recorre como máximo 12 px y el numeral 32 px. Esas diferencias deben producir una profundidad visible sin superponer bloques.
- **Progresión:** transición entre la entrada del bloque en el 90 % de la altura del viewport y su llegada aproximadamente al 55 %. Después queda estable. Revisar los valores con bloques de altura variable; no fijar el scroll a estos porcentajes ni exigir completarlo para leer. Al regresar hacia arriba, el contenido sigue completo y se evita repetir entradas que distraigan.
- **Móvil con efectos disponibles:** conservar planos y perspectiva, con inclinación máxima de 2° y desplazamientos a la mitad. No interacción dependiente del puntero, giros por orientación del teléfono ni gestos adicionales.
- **Texto y controles:** se mantienen en el plano frontal, sin desenfoque ni giro. No se ocultan por una opacidad inicial de cero y no se desplazan al recibir foco. Los numerales grandes pueden ser decorativos porque cada etapa tiene un nombre textual completo.
- **Versión estable:** movimiento reducido, falta de soporte o fallo de efectos dejan todos los planos inmóviles y la lectura íntegra. Si no hay imágenes, continúan títulos, aportes, seis etapas, nombre profesional y contactos.

Sin scroll secuestrado, escenas fijadas, zoom de cámara a pantalla completa, desplazamiento horizontal obligatorio ni destellos. Los efectos no deciden si un contenido existe o puede recibir foco. La selección técnica y el control de rendimiento corresponden a Architecture y Specification.

El PNG registra el estado visual en reposo. La banda de nombres de etapas se plantea como texto animable en una futura implementación, conforme a la indicación recibida; esta animación no se requiere para comprender el recorrido. Specification concretará la transición de profundidad que exige REQ-008 y la variante estable. El PNG no acredita movimiento funcional ni su fluidez.

## Adaptación y accesibilidad

### Composición por ancho

- **1440 px — escritorio:** header en fila; hero en dos columnas; aportes en dos columnas; etapas con título a la izquierda y campos de revisión en una retícula a la derecha; Cerebro en dos áreas; contacto y auditor en dos columnas; pie en una fila. Referencia visual [desktop](docs/prototipo-desktop-art-director-v9.png).
- **768 px — tablet:** header en una fila con las cuatro anclas; hero de dos columnas, con titular y beneficio a la izquierda y explicación y CTA a la derecha; aportes en dos columnas; banda de etapas en una fila de seis elementos; etapas con identificador y título en la columna izquierda y campos en dos columnas a la derecha. El bloque de ejecución conserva su composición en dos zonas. Cerebro distribuye explicación y módulo de compra en dos columnas y presenta sus cuatro componentes en una fila. Contacto y auditor permanecen lado a lado. Referencia visual [tablet](docs/prototipo-tablet-art-director-v9.png).
- **390 px — móvil principal:** header en dos filas, con marca y compra arriba y las cuatro anclas debajo. El hero se convierte en lectura vertical sobre el paisaje, con CTA de ancho disponible. Los aportes forman una lista de una columna. La banda de etapas se reorganiza en dos columnas y tres filas para evitar desplazamiento horizontal. Cada etapa pone número y nombre en primer plano y apila sus cuatro campos; la tarjeta de ejecución pasa a una columna dentro de Specification. Cerebro apila explicación, precio, CTA y cuatro tarjetas en una cuadrícula 2 × 2. Contacto y auditor se apilan, con foto junto al título de Auditor; el menú final permanece en una fila cuando cabe. Referencia visual [móvil](docs/prototipo-mobile-art-director-v9.png).
- **320 px — ancho mínimo comprobado:** el header reduce el ancho de marca y botón; la navegación mantiene sus cuatro elementos en una segunda fila. Los textos se envuelven sin salir del contenedor, el pack conserva sus tarjetas en dos columnas y WhatsApp y correo pasan a filas separadas para evitar cortar la dirección. No se observa desplazamiento horizontal ni pérdida de acciones en el prototipo generado.

Los anchos de 1440, 768, 390 y 320 px son referencias de revisión de NFR-001, no una imposición de breakpoints técnicos. La composición responde al ancho disponible. En la adaptación se priorizan cuerpos de lectura de aproximadamente 17–18 px en móvil y 16–18 px en tablet, con titulares y nombres de etapa dimensionados al espacio útil. Con ampliación de texto al 200 %, los bloques deben crecer y apilarse; no reducir texto para conservar una altura fija.

### Condiciones transversales

- Un H1; H2 para aportes, recorrido, Cerebro y contacto; H3 para cada etapa. Las etiquetas de sus cuatro campos no crean una jerarquía artificial de títulos. Orden semántico y visual coincidentes.
- Usar enlace para navegación y destinos externos; botón para pausar o reproducir. Todas las acciones se operan por teclado y con foco visible. No añadir foco a elementos decorativos ni a bloques sin acción.
- Objetivo de diseño para zonas de toque de al menos 44 × 44 px y CTA de al menos 48 px de alto, con separación suficiente. Los enlaces dentro de párrafos conservan identificación textual y espacio de línea.
- Contraste mínimo de texto 4,5:1 o 3:1 para texto grande según el contrato; controles y foco 3:1 cuando corresponda. No confiar solo en color para distinguir enlaces o estados.
- Logo con alternativa «Odiseo» cuando es informativo; dentro del enlace de inicio, evitar anunciar dos veces el mismo nombre. Video y poster ambientales se tratan como decoración; la marca textual y el contenido comercial permanecen independientes.
- Control ambiental con nombre y estado coherentes, sin anuncios continuos de reproducción. El estado de error se comunica una vez; no anunciar cada fotograma ni el desplazamiento de planos al lector de pantalla.
- Si se bloquean video, imágenes ambientales o efectos por separado, siguen disponibles propuesta, siete aportes, seis etapas, identidad textual y contactos. No usar una pantalla de carga como paso obligatorio.
- La lectura y el contacto preceden a la descarga del video; reservar tamaño de imágenes y medio para evitar saltos. Conservar como contrato NFR-004: mediana de tres cargas sin caché por perfil Lighthouse, LCP ≤ 2,5 s y CLS ≤ 0,1, con configuración y resultados documentados al implementar.
- Conservar la matriz de NFR-006: Chrome, Firefox y Safari de escritorio, Safari iOS y Chrome Android, versiones estables registradas al verificar. La representación visual no acredita compatibilidad ni accesibilidad en navegador.
- No agregar rastreo, captación propia ni integraciones por tomar elementos de las referencias. Los enlaces identifican los servicios externos antes de salir.

## Trazabilidad y revisión prevista

La revisión del diseño comprobará estas correspondencias sin sustituir las verificaciones futuras de implementación:

- **REQ-001 / HU-001:** S-01 identifica servicio, público, propuesta y CTA antes de S-03.
- **REQ-002 / HU-001 y HU-002:** S-02 contiene los siete aportes; S-03 explica contexto acumulado y revisión de cambios. X-01 hace explícita la relación entre skills, ejecutor de tareas Bash, proveedor de IA y responsabilidad profesional, sin prometer ahorro ni resultados medidos.
- **REQ-003 / HU-002 y HU-003:** E-01 a E-06 en orden y con cuatro campos por etapa; X-01 es un bloque visible entre Specification y Delivery que explica planificación, implementación, pruebas, revisión y correcciones. Comprobar que el diseño generado lo incluya, que no aparezca como séptima etapa y que se entienda quién opera y aprueba las tareas.
- **REQ-004 / HU-004:** S-04 ofrece el teléfono de WhatsApp como canal de contacto; el hero y el bloque de contacto presentan el CTA «Veamos a tu proyecto». Mantener el destino de D-001 y una alternativa por correo accesible. El requisito aprobado pide marca de WhatsApp junto a la acción, aspecto que no se representa en el PNG y debe conservarse en la especificación de interacción.
- **REQ-005 / HU-004:** correo visible, seleccionable y enlazado en S-04. Architecture resolverá la medida contra spam sin ocultar el canal a teclado o lector de pantalla.
- **REQ-006 / HU-005:** S-04 reúne retrato circular, título «Auditor», frase de revisión, atribución «by Ricardo Castillo» y enlaces «Portafolio» y «LinkedIn». El nombre completo de Ricardo sigue en la atribución.
- **REQ-007 / HU-006:** S-01 y M-01 definen el video ambiental y su alternativa estática. El PNG no muestra control; si se mantiene autoplay, Specification debe definir el control accesible exigido por el requisito antes de implementar.
- **REQ-008 / HU-006:** M-02 especifica profundidad visual y movimiento relativo del hero y las etapas como comportamiento de implementación; el PNG documenta la composición en reposo y no acredita movimiento funcional.
- **NFR-001 y NFR-002:** retícula, tipografía, contrastes, controles, semántica y adaptación a 320/390/768/1440 px y texto al 200 %.
- **NFR-003 y NFR-004:** M-01/M-02, carga no bloqueante, tamaños reservados, variante estática y conservación de lectura/contacto sin recursos ambientales.
- **NFR-005:** destinos externos identificados y ausencia de captación propia; publicación requerida en `odiseo.ricardocastillo.com` con HTTPS, a resolver y comprobar en las etapas técnicas.
- **NFR-006:** conservar matriz de navegadores y variantes simplificadas. Esta especificación describe el comportamiento esperado y no lo acredita como probado.
- **BR-001:** contenido sin resultados inventados; beneficios como objetivos sujetos a evaluación.
- **BR-002:** revisión y responsabilidad humana explícitas en aportes y en las seis etapas.
- **BR-003:** contacto y seguimiento comercial externos, sin simular envíos ni conversaciones realizadas.
- **BR-004:** sin cobro de seña ni publicación del porcentaje o de condiciones comerciales no confirmadas.
- **BR-005:** piloto sin afirmar lanzamiento, eficacia medida o plataforma de autoservicio.
- **BR-006:** identidad, idioma y recursos definidos, sin sustituciones silenciosas.

Comprobaciones de la revisión actual: control de dependencias e integridad de Design; comparación con `prototipo-desktop-art-director-v9.png`; verificación de rutas locales del logo, retrato, paleta y archivos de Inter Tight. El PNG representa una composición estática. No se declaran pruebas de interfaz, accesibilidad implementada, enlaces externos, rendimiento, lector de pantalla, navegadores ni aprobación visual humana. Las comprobaciones históricas del video y las referencias se describen en sus fuentes; no sustituyen pruebas de implementación.

## Fuentes y registro de cambios

- **F1:** [REQUIREMENTS.md, 0.2.1](../02-requirements/REQUIREMENTS.md), entrada aprobada: REQ-001 a REQ-008, NFR-001 a NFR-006, BR-001 a BR-006 y decisiones D-001 a D-006.
- **F2:** [ANALYSIS.md, 0.3.1](../01-analysis/ANALYSIS.md), entrada aprobada de contexto: público, propuesta, alcance y responsabilidad profesional.
- **F3:** [NOTES.md de Design](docs/NOTES.md), referencias Tara, Typewave, Heroicons, fuentes y variante horizontal del header.
- **F4:** [Notes.md de Requirements](../02-requirements/docs/Notes.md), material de apoyo: contenido, metáfora del video, profundidad y siete aportes. Se interpreta dentro del contrato F1.
- **F5:** [README.md](../../README.md), flujo de preparación, revisión y posterior aprobación; [odiseo.settings.json](../../odiseo.settings.json), estados y dependencias.
- **F6:** [Typewave](https://typewave.blendmodes.com/), [Tara](https://tara.com/) y [Heroicons](https://heroicons.dev/), consulta del 2026-12-08 con alcance descrito en Referencias.
- **F7:** recursos originales enlazados en Inventario; dimensiones, duración y peso leídos localmente en la consolidación inicial. Inter Tight y ambos logos SVG están disponibles localmente. La referencia a contraste de WCAG 2.2 y el protocolo de calidad se conservan desde F1, sin afirmar una auditoría integral ni cumplimiento medido de la página.
- **F9:** consulta de metadatos de la biblioteca Heroicons el 2026-12-09: la biblioteca referenciada ofrece familias Micro, Mini, Outline y Solid. La selección de iconos del prototipo se considera ilustrativa; su procedencia y licencia se revisarán antes de implementar.
- **F11:** aclaración de Ricardo del 2026-12-09: hacer visible en la presentación la capacidad del Bash para coordinar tareas; observación de que el brief solo incluía una nota genérica de implementación. Se concreta como bloque X-01 dentro del alcance de REQ-002 y REQ-003.
- **F12:** [runtime de tareas](../../scripts/runtime.py), [prompt de planning](../../templates/ai-private/prompts/PLANNING.md) y [prompt de implementación](../../templates/ai-private/prompts/FEATURE.md): referencias internas de la capacidad descrita y de sus controles. No son evidencia de resultados comerciales ni de un proyecto implementado mediante la página.

- **0.7.0 — 2026-12-17:** se agregan adaptaciones específicas para tablet y móvil desde el desktop final. Se documentan la reorganización de módulos, el cambio de jerarquía tipográfica por ancho, la banda de etapas adaptable y el apilado de Cerebro y contacto. La etapa queda en `in_review` para revisión humana.
- **0.6.0 — 2026-12-17:** se documenta la versión desktop final del prototipo. Se alinean el hero, la banda de etapas, las superficies alternas, Cerebro y la sección unificada de contacto y auditor; se actualizan los textos de compra, botones, pie y trazabilidad.
