---
project: odiseo-project
stage: design
status: in_review
version: 0.4.0
workflow_version: 1.0.0
---

# DESIGN

## Propósito y alcance del brief

Preparar el diseño de una onepage de Odiseo para empresarios que desarrollan aplicaciones para una cartera de clientes. El visitante debe entender cómo la orquestación humana + IA organiza el proyecto, aporta bases para presupuestar y planificar tiempos, y permite conversar con Ricardo Castillo por WhatsApp o correo.

Este documento consolida la experiencia, el contenido y la dirección visual para crear después una propuesta editable en Figma. La entrada contractual es [REQUIREMENTS.md aprobado, versión 0.2.0](../02-requirements/REQUIREMENTS.md), complementada por [DISCOVERY.md aprobado, versión 0.3.0](../01-discovery/DISCOVERY.md). Se conserva el alcance y los identificadores de requisitos. Las medidas, textos y coreografías quedan sujetos a revisión humana y ajuste visual en Figma. Las correcciones solicitadas por Ricardo el 2026-12-09 fijan la proporción áurea como criterio del sistema dimensional, el uso de los futuros logos SVG y la preparación de un sistema de diseño exportable como tokens; no equivalen a la aprobación de esta etapa.

El entregable de esta tarea es este documento. Todavía no existe una propuesta visual ni un prototipo Figma vinculados. La biblioteca de iconos y el archivo de destino de Odiseo se distinguen en Preparación del posterior trabajo en Figma. No se elige stack, librería, hosting ni proveedor de IA. No se diseñan registro, panel del orquestador, calculadora, pagos, formularios de captación, analítica o versión inglesa. La seña del 20 % queda en el proceso comercial externo y no se publica en esta propuesta.

## Entradas, decisiones y discrepancias resueltas

- **Hechos de la entrada aprobada:** página en español; WhatsApp principal; correo alternativo; seis etapas verticales; video ambiental; profundidad 3D; adaptación con mejora progresiva y degradación funcional; responsabilidad profesional al pie. La futura traducción debe poder prepararse desde fuentes de contenido independientes, sin exigir cambiar el idioma en este MVP.
- **Contactos concretados en D-001 de Requirements:** WhatsApp `+598 98305205`, correo `abcdise@gmail.com`, LinkedIn `https://www.linkedin.com/in/ricardocastillo-dev/`. Esas respuestas posteriores resuelven los párrafos anteriores que todavía dicen «pendiente». No se alteró el documento aprobado.
- **Rutas reales:** el retrato es `foto-perfil.jpeg` y la paleta `paleta-de-colores.jpeg`; las menciones a `.jpg` en D-002 son discrepancias de extensión. Las rutas relativas válidas están en el inventario de este documento.
- **Variantes de marca:** NOTES.md identifica la composición horizontal para el header. Por indicación de Ricardo del 2026-12-09, las fuentes definitivas serán `logo-iso-small.svg` y `odiseo-final.svg`, conservando sus nombres base y sustituyendo la extensión PNG. Los SVG se aportarán antes de crear Figma; aún no están disponibles localmente. Los PNG existentes son antecedentes visuales, no las fuentes para el diseño futuro. Confirmar composición, proporciones y fondos en los SVG al recibirlos, sin inferirlos automáticamente del raster.
- **Decisiones de esta revisión:** Aspekta dispone del conjunto completo de pesos locales; tamaños tipográficos, anchos y espacios se derivan de una escala áurea; Figma deberá definir fundamentos, componentes y tokens exportables. Se incorpora la biblioteca Heroicons de Figma indicada por Ricardo para reutilizar sus elementos vectoriales. React es un posible consumidor futuro, sin fijar todavía el framework.
- **Propuestas visuales por revisar:** hero con texto y medio separados, navegación de tres anclas sin menú desplegable, dirección editorial, combinación Cinzel + Aspekta, asignación de tokens a componentes, textos públicos y comportamiento de movimiento descritos debajo.
- **Supuestos de trabajo:** la consulta parte de un proyecto de la cartera del visitante; basta explicar el servicio sin enseñar una interfaz operable del orquestador. No se presupone equipo, cartera de clientes propia, eficacia medida ni disponibilidad pública de una plataforma.

## Dirección visual y uso de referencias

La propuesta combina una identidad clásica asociada al viaje con lectura contemporánea: títulos Cinzel, cuerpo Aspekta, fondos azul profundo y crema, numeración amplia y una línea que conecta el recorrido. El casco, las columnas y el video expresan el proceso; las decisiones, los entregables y la persona responsable sostienen la explicación comercial. Se prioriza el espacio entre bloques y una jerarquía clara, con impacto concentrado en el hero y las transiciones de las etapas.

Referencias aportadas en [NOTES.md](docs/NOTES.md), consultadas el 2026-12-08:

- **[Typewave](https://typewave.blendmodes.com/):** se pudo consultar su estructura textual: promesa inicial, acción principal, recorrido numerado y explicación por bloques. Se toma como guía para la jerarquía del hero y el ritmo explicativo de las etapas. No se adopta su contenido comercial, compra, planes ni plugin; no hace falta adquirirlo para usar las tipografías locales.
- **[Tara](https://tara.com/):** se pudo consultar una estructura de propuesta breve, secciones de capacidades y reiteración de la acción al cierre. Se toma como guía de síntesis inicial y cierre de contacto. No se trasladan productos financieros, formularios, premios ni marcas asociadas.
- **[Heroicons — biblioteca en Figma](https://www.figma.com/design/Pa1ubwYaBc4NINQa2qVSmz/Heroicons--Community-?node-id=0-1):** fuente vectorial indicada por Ricardo el 2026-12-09 para transferir los iconos de interfaz al futuro diseño. La consulta de metadatos de la página `Icons` confirmó componentes `heroicons-outline`, `heroicons-solid`, `heroicons-mini` y `heroicons-micro`. Al crear el diseño, reutilizar o importar los componentes seleccionados conservando sus vectores editables y registrar su procedencia. Esta consulta acredita estructura, no una revisión visual de cada icono ni su licencia. El icono de marca de WhatsApp mantiene una fuente independiente. La URL anterior [heroicons.dev](https://heroicons.dev/) queda como referencia secundaria; su consulta textual del 2026-12-08 no devolvió contenido legible.

La consulta de Typewave y Tara no incluyó una inspección visual interactiva de esas páginas: no se les atribuyen colores, composición exacta, efectos 3D ni animaciones observadas. La dirección visual y la coreografía de Odiseo son propuestas propias para revisión. Al crear Figma, revisar visualmente esas referencias y registrar cualquier ajuste sin copiar recursos ajenos.

## Estructura, navegación y flujos

Una sola página con lectura y desplazamiento vertical naturales. Orden continuo: header → presentación → aportes del método → recorrido de seis etapas, con un bloque de ejecución entre Specification y Delivery → contacto → pie profesional. Ninguna sección esencial depende de un carrusel, pestaña, acordeón o animación para aparecer.

### S-00 — Header

Fondo blanco como superficie propuesta para la marca horizontal; comprobar su aplicación con el SVG definitivo. Logo a la izquierda enlazado a `#inicio`; nombre accesible «Odiseo, inicio». A la derecha, enlaces «Método» → `#metodo`, «Etapas» → `#etapas` y «Contacto» → `#contacto`. El primer elemento de teclado es «Saltar al contenido», visible al recibir foco.

En escritorio, ancho propuesto del logo de 187,91 px (`space/8`); en móvil, 116,14 px (`space/7`), con altura automática según el `viewBox` del SVG definitivo. Son valores derivados de la escala áurea. Padding vertical inicial de 16,94 px (`space/3`), ajustado desde los tokens si la legibilidad del lema o los controles lo requieren. En móvil, marca en primera fila y tres anclas en segunda, con altura total flexible. El nombre accesible identifica la marca; revisar la legibilidad óptica y el área de respeto en Figma, sin deformar el SVG ni forzar una altura fija.

El header permanece en el flujo, sin fijación al viewport. Esto evita tapar secciones o foco y deja espacio al contenido en móvil. Los enlaces ancla llevan al encabezado correspondiente y conservan una posición de lectura útil para teclado; no se fuerza desplazamiento suave con movimiento reducido.

### S-01 — Presentación · `#inicio`

Fondo azul profundo. En escritorio, texto y visual reparten el ancho útil, descontado el espacio entre ellos, en proporción áurea: aproximadamente 61,8 % para texto y 38,2 % para visual; en móvil, texto, contactos y luego medio ambiental. La propuesta y el CTA aparecen antes de las etapas y no esperan al video. El texto va sobre una superficie sólida, nunca sobre fotogramas cambiantes.

- Antetítulo: «Orquestación humana + IA para proyectos de aplicaciones».
- H1: «Un rumbo claro para tus proyectos de aplicaciones».
- Cuerpo: «Odiseo organiza el desarrollo con IA en etapas conectadas y revisadas por un profesional. Para empresas que desarrollan aplicaciones para sus clientes, aporta una base para acordar alcance, fundamentar presupuestos y planificar tiempos con mayor claridad».
- CTA principal: Botón con icono de WhatsApp a la izquierda y texto: «Quiero saber más».
- Enlace secundario cercano: «Prefiero enviar un correo».
- Enlace de continuidad: «Conocé las seis etapas» → `#etapas`.

El medio es un panel de proporción aproximada 16:9 con el video o su imagen alternativa. Mostrar la composición completa mediante ajuste sin recorte; aceptar bandas del color de superficie antes que cortar el casco o la transformación. No usar `odiseo-final.svg` como una segunda cabecera grande junto al logo ya presente. La elección de este panel frente a un background a pantalla completa es una propuesta revisable de Design, como permite REQ-007.

### S-02 — Aportes del método · `#metodo`

Sección crema con H2 «Decisiones claras para presupuestar y avanzar». Introducción: «Cada decisión documentada alimenta el siguiente paso. Cuando algo cambia, se revisa el trabajo afectado antes de continuar».

Siete bloques breves, con título y párrafo siempre visibles. En escritorio se distribuyen en dos columnas, conservando el orden de lectura; el último ocupa el ancho disponible. En móvil forman una columna. No usar una colección de siete tarjetas con efectos independientes: divisores y separación bastan para facilitar el escaneo.

1. **Un rumbo acordado.** «Definimos objetivos, alcance y criterios para explicar qué se va a construir y sobre qué bases se estima».
2. **Entregables revisables.** «Cada etapa deja un resultado que el profesional revisa antes de avanzar. Eso permite comunicar avances concretos al cliente».
3. **Contexto para cada tarea.** «Las decisiones acordadas acompañan el trabajo siguiente, para trabajar sobre una base compartida».
4. **Cambios con contexto.** «Si cambia una decisión, se identifica el trabajo dependiente que requiere revisión y se evalúa su efecto en el alcance y las estimaciones».
5. **Trazabilidad.** «Lo solicitado se relaciona con lo planificado, implementado y verificado, para explicar qué atiende cada trabajo y con qué evidencia».
6. **Continuidad del conocimiento.** «El conocimiento queda documentado en archivos del proyecto para poder retomarlo sin depender solo de una conversación».
7. **Responsabilidad profesional.** «Una persona revisa los resultados de la IA, pide correcciones y acepta los entregables».

Cierre de sección: «Calidad, eficiencia y mejora de tiempos son los objetivos del método. Sus resultados deben evaluarse en cada proyecto». No añadir cifras, testimonios, ahorro de tokens ni garantías de rapidez o de precio.

### S-03 — Recorrido de etapas · `#etapas`

H2 «Seis etapas, con revisión profesional». Introducción: «El contexto de una etapa alimenta la siguiente. Cada entregable se revisa antes de avanzar; si una decisión cambia, se vuelve sobre el trabajo afectado».

Seis bloques apilados en orden fijo, con número 01–06, nombre metodológico, subtítulo español y cuatro campos visibles. En escritorio, número y título ocupan aproximadamente el 38,2 % del ancho útil y la explicación el 61,8 %, descontada la separación entre ambos; en móvil, todo en una columna. La línea de recorrido y los números grandes son decorativos. No comunicar un porcentaje de avance real ni una etapa «aprobada» del proyecto del visitante.

#### E-01 — Discovery · Acordar el rumbo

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

Esta sección tendrá una imagen representativa de la herramienta, la que será desplegada de acuerdo a la decisión de animación propuesta de acuerdo a las instrucciones, la misma se provee en ./docs/bash.png

Cierre visible: «Las skills construyen el conocimiento del proyecto. El Bash coordina su ejecución con IA. El profesional revisa y decide». La revisión humana acompaña las tareas; el dibujo no debe sugerir que solo ocurre al final. Las tareas pueden repetirse para resolver hallazgos antes de preparar Delivery, sin prometer implementación autónoma ni resultados ya verificados para un proyecto particular.

En escritorio, título y explicación pueden distribuirse en proporción 38,2 % / 61,8 %, con las cuatro tareas en una lista breve dentro de la zona de contenido. En móvil se apilan respetando el orden de lectura. Usar los tokens áureos, superficies y tipografía del sistema. Crear un componente propio para el bloque y conservar todo el texto accesible sin acordeones ni efectos de aparición obligatorios. La versión con movimiento reducido muestra el mismo contenido estable.

Es una explicación del trabajo realizado en el entorno del profesional. Las tareas se representan como contenido informativo: no hay terminal ejecutable, selector de proveedor ni botones para lanzar tareas desde la onepage. Este desarrollo editorial concreta REQ-002 y la condición de REQ-003 sobre implementación y verificaciones entre especificación y entrega; no añade funcionalidad a la página ni modifica los contratos aprobados.

#### E-06 — Delivery · Revisar el resultado

- **Propósito:** «Presentar el resultado implementado para su aceptación».
- **Qué se define:** «Qué se entrega, qué se comprobó y qué limitaciones permanecen».
- **Qué queda:** «Un documento de entrega con evidencia de las comprobaciones realizadas».
- **Revisión profesional:** «Contrastar el resultado y la evidencia con lo acordado antes de aceptarlo».

### S-04 — Contacto · `#contacto`

H2 «Conversemos sobre un proyecto de tu cartera». Cuerpo: «Contame qué aplicación necesitás desarrollar para tu cliente y en qué punto estás. Podemos conversar sobre cómo aplicar el método a ese proyecto».

CTA principal idéntico al del hero. Debajo: «WhatsApp: +598 98305205». Alternativa visible: «¿Preferís correo? Escribime a abcdise@gmail.com». La dirección puede seleccionarse y copiarse; además tiene enlace para abrir el cliente de correo. Texto de contexto: «El primer contacto es por WhatsApp; el seguimiento formal puede continuar por correo».

No formulario, botón de contratación, calendario, precio ni envío automático. No se declara disponibilidad inmediata ni se promete un tiempo de respuesta. No se agrega un botón flotante que tape el contenido en móvil.

### S-05 — Pie profesional

Retrato circular de Ricardo, 116,14 px de diámetro en escritorio (`space/7`) y 71,78 px en móvil (`space/6`), derivados de la escala áurea. Recorte centrado en el rostro, evitando incluir a la persona parcialmente visible en el borde derecho del original; revisar el encuadre en Figma. Sin estirar ni ampliar más allá de lo necesario.

Contenido visible: «Ricardo Castillo», «Método y revisión profesional por Ricardo Castillo», enlaces «Web de Ricardo Castillo» y «LinkedIn de Ricardo Castillo». Atribución final literal «by Ricardo Castillo», enlazada a su web. No sustituir la frase profesional por la atribución: ambas están pedidas por REQ-006.

### Flujos principales

- **F-01 — Evaluar y consultar:** inicio → propuesta → CTA de WhatsApp → servicio externo. Puede completarse sin recorrer las seis etapas ni reproducir el video.
- **F-02 — Entender el método:** inicio o ancla Método → siete aportes → Discovery a Specification → X-01 «Del contexto a la ejecución» → Delivery → contacto. Todo el contenido se lee en el flujo normal, con las seis etapas y la relación entre contexto, tareas del Bash y revisión profesional.
- **F-03 — Usar otro canal:** hero o contacto → correo visible → copiar dirección o abrir cliente. Si no se dispone de WhatsApp o de un cliente de correo configurado, la dirección sigue disponible.
- **F-04 — Conocer al responsable:** pie → web profesional o LinkedIn. El texto del enlace anuncia su destino.
- **F-05 — Recorrer sin movimiento:** misma estructura, contenido y contactos; imagen estática en lugar de autoplay y planos decorativos inmóviles. Ningún mensaje explica tecnologías internas al visitante.

## Contenido, destinos y microtextos

Tono cercano y profesional, en español rioplatense moderado: «conocé», «contame», «escribime». Explicar la orquestación desde las decisiones del proyecto. Conservar los seis nombres metodológicos acompañados por una explicación en español. «On board the journey» permanece como lema de marca, sin crear un selector de idioma.

Destinos de diseño tomados de Requirements y Discovery; aún no se ha realizado una prueba funcional externa:

- **WhatsApp:** `https://wa.me/59898305205`. Normaliza el número confirmado eliminando espacios y el signo `+`. Texto accesible: «Conversemos sobre tu proyecto por WhatsApp». Sin mensaje preenviado en esta propuesta; el visitante escribe y decide si envía.
- **Correo:** `mailto:abcdise@gmail.com`. Texto visible y copiable: `abcdise@gmail.com`. El enlace secundario del hero puede usar «Prefiero escribir por correo» con nombre accesible que incluya el canal y la dirección.
- **Web y atribución:** `https://www.ricardocastillo.com`.
- **LinkedIn:** `https://www.linkedin.com/in/ricardocastillo-dev/`.

Propuesta: abrir los destinos en el contexto habitual del navegador o de la aplicación asociada, sin forzar pestañas nuevas. La página no muestra una confirmación de «mensaje enviado» porque no conoce ese resultado. No realizar envíos reales durante las pruebas.

Mensajes del medio ambiental: «Pausar animación», «Reanudar animación», «Reproducir animación» y «Volver a reproducir animación», según el estado. Estado de error, junto a la alternativa: «La animación no está disponible. Podés seguir recorriendo la página». No simular una carga indefinida ni pedir al usuario resolver el error para continuar.

Para facilitar la futura traducción, identificar unidades de contenido por sección y función: `hero.title`, `hero.body`, `contact.primary`, `stages.discovery.purpose`, etc. Son referencias de contenido, no una elección de formato o implementación. Todos los textos públicos, nombres accesibles y mensajes deben poder mantenerse desde fuentes independientes en Architecture y Specification; en Figma deben seguir siendo capas editables. Usar texto completo para revisar saltos y expansión, sin títulos incrustados en nuevas imágenes.

## Sistema visual propuesto

### Color y contraste

Paleta de la fuente original [paleta-de-colores.jpeg](../01-discovery/docs/paleta-de-colores.jpeg). Roles propuestos:

- `brand/ink` — `#1D2C40`: fondo principal oscuro y texto sobre crema; CTA principal sobre superficie clara.
- `surface/slate` — `#364959`: planos secundarios, fondo de algunos bloques de etapa y texto secundario sobre crema.
- `accent/teal` — `#7CA2A6`: línea del viaje, indicadores y acentos sobre azul profundo; no texto pequeño sobre crema.
- `surface/paper` — `#F2EDDF`: fondo de lectura y texto principal sobre azul.
- `accent/clay` — `#D9B4A7`: detalles puntuales y superficies de énfasis con texto azul oscuro.
- `surface/logo` — `#FFFFFF`: superficie propuesta del header; validar contraste y aplicación con los SVG definitivos sin atribuirles de antemano un fondo opaco.

Contrastes calculados localmente sobre colores sólidos con luminancia sRGB: crema/azul profundo **12,08:1**; crema/pizarra **7,97:1**; verde grisáceo/azul profundo **5,10:1**; arcilla/azul profundo **7,42:1**. Esas parejas sirven para texto normal. Verde grisáceo/crema da **2,37:1** y arcilla/crema **1,63:1**: no usarlos para texto o límites necesarios de controles sobre crema. Pizarra/azul profundo da **1,52:1**: una diferencia entre esas superficies no basta para reconocer un control.

CTA en fondo oscuro: superficie crema, texto e icono azul profundo. En fondo claro: superficie azul profundo, texto e icono crema. En hover puede usarse arcilla conservando texto oscuro; en pressed, verde grisáceo con texto oscuro. El foco queda independiente del cambio de color: anillo crema en superficies oscuras y azul profundo en superficies claras, 2 px con separación de 3 px. Revisar cada combinación adyacente, incluida la separación del botón y del anillo.

Estos cálculos no verifican capturas, transparencias ni todos los estados finales. Repetir la comprobación en Figma y en implementación contra NFR-002. No superponer texto esencial al video ni reducir opacidad del texto para resolver jerarquía.

### Tipografía

Fuentes locales de [docs/fonts/](docs/fonts/), conservadas en sus carpetas existentes.

- **Disponibilidad de Aspekta:** hay 20 pesos estáticos, del 50 al 1000 en pasos de 50, en [OTF](docs/fonts/aspekta/otf/), [TTF](docs/fonts/aspekta/ttf/) y [WOFF2](docs/fonts/aspekta/webfonts/). También existen [AspektaVF.ttf](docs/fonts/aspekta/variable/AspektaVF.ttf) y [AspektaVF.woff2](docs/fonts/aspekta/variable/AspektaVF.woff2); el CSS suministrado declara para la variable el rango 100–900. No equiparar ese rango con los extremos de los archivos estáticos sin verificar la fuente. Los archivos 500 y 550 de la raíz se conservan como antecedentes, sin limitar la selección a esos dos pesos.
- **Familias y pesos propuestos:** Cinzel Medium 500 para H1/H2 y Cinzel Regular 400 para numerales decorativos; Aspekta 500 para cuerpo y Aspekta 550 para H3, navegación, etiquetas y CTA. Ahora pueden seleccionarse otros pesos reales de Aspekta al revisar Figma: documentar su función en el sistema y exportar el peso correspondiente, sin sintetizar negritas ni cargar todos los archivos por defecto.
- **Escala tipográfica:** base legible de 16 px (`font/size/0`), razón áurea φ = (1 + √5) / 2 ≈ 1,618034. Los niveles principales usan `16 × φ^n`. Para jerarquías intermedias se admiten medios pasos de esa misma razón, `font/size/k = 16 × φ^(k/2)`: 16; 20,35; 25,89; 32,93; 41,89; 53,28; 67,78; 86,21 y 109,67 px. Son resultados redondeados de una fórmula común, no incrementos independientes.
- **Asignación inicial de estilos:** H1 escritorio 67,78/86,21 px, tablet 53,28/67,78 y móvil 41,89/53,28; a 320 px puede usar 32,93/41,89 si lo requiere el ajuste. H2: 41,89/53,28, 32,93/41,89 y 25,89/32,93 respectivamente. H3: 25,89/32,93 en escritorio y 20,35/25,89 en móvil. El formato es tamaño/interlineado y ambos valores pertenecen a la escala.
- **Lectura y controles:** cuerpo de 20,35/32,93 px en escritorio y 16/25,89 en móvil; auxiliares, navegación y CTA de al menos 16/25,89. Numerales decorativos de 109,67 px en escritorio y 67,78 px en móvil, sin sustituir títulos ni nombres accesibles. Usar caja de frase, evitando mayúsculas extensas o espaciado amplio en párrafos.

En Figma, registrar tamaños, interlineados, pesos y familias como estilos y tokens; verificar saltos y lectura con texto real antes de cerrar su asignación. Las diferencias necesarias por ajuste óptico o accesibilidad se documentan como excepciones justificadas, sin crear otra escala arbitraria. Instalar o habilitar los TTF/OTF autorizados y comprobar su disponibilidad en el entorno que creará Figma; ya no se considera pendiente conseguir un formato distinto de WOFF2. En la futura web, una familia de reserva legible mantendrá contenido y acciones mientras carga la fuente; Architecture concretará esa estrategia.

### Retícula, espacio y superficies

El sistema dimensional sigue la proporción áurea para relacionar anchos de composición, tamaños de componentes, márgenes, padding, separaciones y radios. Unidad espacial de 4 px, equivalente a un cuarto del tamaño tipográfico base: `space/n = 4 × φ^n`. Serie inicial, redondeada a dos decimales: 4; 6,47; 10,47; 16,94; 27,42; 44,36; 71,78; 116,14; 187,91; 304,05; 491,97; 796,02 y 1287,99 px (`space/0` a `space/12`). Conservar la fórmula y el valor exportado; cualquier redondeo óptico adicional deberá quedar registrado en el token.

- **Contenedor:** ancho máximo inicial de 1287,99 px (`space/12`). El ancho efectivo es el menor entre ese máximo y el espacio disponible después de márgenes. Márgenes mínimos propuestos: 71,78 px en escritorio, 27,42 en tablet y 16,94 en móvil, incluido el frame de 320 px. El diseño se adapta al viewport y nunca lo desborda para conservar una medida áurea.
- **Retícula y reparto:** hero en columnas 61,8 % / 38,2 % y etapas en 38,2 % / 61,8 %, calculadas sobre el ancho disponible después del gap. Gap inicial de 44,36 px en escritorio y 27,42 px en composiciones más compactas. Los aportes repetidos pueden compartir columnas iguales; se mantiene la misma familia de anchos y separaciones. En tablet o móvil se pasa a una columna cuando el contenido lo requiere.
- **Lectura:** ancho máximo inicial de párrafo de 491,97 px (`space/10`), limitado por su contenedor. Revisar aproximadamente 65 caracteres por línea con la fuente y el tamaño reales, sin forzar saltos manuales ni ampliar el ancho si empeora la lectura.
- **Espaciado vertical:** separación inicial entre secciones de 116,14 px en escritorio y 71,78 en tablet/móvil; distancia entre título y cuerpo de 16,94 o 27,42 px según jerarquía. El resto de espacios se asigna desde la serie. Los bloques crecen con el texto y el hero no recorta CTA o contenido al ampliar texto.
- **Superficies:** hero azul; aportes crema; etapas con azul/pizarra y descansos crema; contacto crema y pie azul. Radios iniciales de 10,47 px en botones y 16,94 px en el panel ambiental. Sombras suaves para planos decorativos; los bordes funcionales requieren contraste suficiente.

La relación áurea guía la composición y los tamaños, sin deformar recursos ni sustituir condiciones de uso: logos e imágenes conservan su relación de aspecto; el video mantiene aproximadamente 16:9; los iconos conservan la geometría del original; los objetivos táctiles y el texto respetan los mínimos de accesibilidad. Los frames de comprobación, el grosor de foco y los parámetros de movimiento responden a su función y no se convierten artificialmente en proporciones áureas. Las excepciones se explican en Figma y en los tokens semánticos pertinentes.

### Componentes y estados para Figma

- **Enlace de navegación:** default, hover, focus y pressed; subrayado o marca además de color. Sin estado deshabilitado ni indicador ficticio de etapa aprobada.
- **CTA de WhatsApp:** icono de marca y texto; variantes en superficie clara y oscura; default, hover, focus y pressed. Altura mínima propuesta de 44,36 px (`space/5`), padding horizontal de 27,42 px (`space/4`) y separación entre icono y texto de 10,47 px (`space/2`); conservar el área táctil mínima de 44 × 44 px. En móvil, permitir texto de dos líneas y altura automática. El icono decorativo no repite el nombre anunciado por el enlace.
- **Enlace de correo o perfil:** subrayado y nombre de destino; mismos estados de enlace. Si el texto es una dirección, permitir salto sin perder caracteres ni impedir selección.
- **Bloque de aporte:** título + párrafo, sin interacción. No añadir affordance de botón ni hover que sugiera apertura.
- **Bloque de etapa:** número + nombre + subtítulo + cuatro campos. Variantes clara/oscura y adaptación a una columna; estados visuales de entrada, reposo y movimiento reducido. No son estados de avance del visitante.
- **Bloque de ejecución X-01:** título + explicación + cuatro tareas + detalle técnico y cierre de responsabilidades. Adaptación en dos columnas o una columna, con texto siempre visible y variante estable. Es informativo y no presenta controles para ejecutar tareas.
- **Panel ambiental:** poster, carga no bloqueante, reproducción, pausa, fin, reproducción bloqueada, error y movimiento reducido. El control conserva espacio y posición entre estados para no desplazar una acción.
- **Bloque profesional:** retrato + nombre + responsabilidad + dos enlaces; fila en escritorio y columna en móvil.

Iconos de interfaz: reutilizar los componentes vectoriales de la biblioteca Heroicons enlazada, con estilo consistente y sin usar el icono como única explicación. Elegir una familia según función y legibilidad; la consulta confirmó versiones nativas Micro de 16 px, Mini de 20 px y Outline/Solid de 24 px. Esas dimensiones son propias del recurso; sus contenedores y separaciones se asignan desde la escala áurea, sin deformar el dibujo para cumplir una fórmula. WhatsApp requiere un recurso de marca autorizado, independiente de los iconos genéricos; no sustituirlo por un teléfono y declarar REQ-004 completo. Su fuente concreta y permisos se registrarán al seleccionarlo para Figma. Las figuras decorativas adicionales pueden ser líneas, planos y numerales propios, sin inventar nuevas ilustraciones de marca.

### Sistema de diseño y tokens para el futuro Figma

Al crear Figma se deberá especificar un sistema de diseño reutilizable, proporcionado a esta onepage, con fundamentos, estilos, componentes y sus estados. No se limita a dibujar las pantallas: cada medida y estilo compartido debe tener una referencia consistente que pueda trasladarse al desarrollo.

- **Fundamentos:** colores de marca y roles semánticos, escala áurea de tamaños y espaciados, anchos y márgenes, retícula, radios, bordes, sombras, familias, pesos, tamaños e interlineados; también parámetros de movimiento y variantes de adaptación que realmente se utilicen.
- **Organización:** tokens primitivos para valores base y tokens semánticos para su función. Por ejemplo, `primitive/color/ink` alimenta `brand/ink`; `layout/content/max` referencia `space/12`; `component/cta/padding-x` referencia `space/4`. Conservar nombres estables y referencias entre tokens para evitar valores repetidos sin relación.
- **Aplicación en Figma:** usar variables donde la propiedad lo permita, estilos reutilizables para tipografía y efectos, y componentes con auto layout y variantes para navegación, CTA, enlaces, etapas, bloque de ejecución X-01, medio ambiental y bloque profesional. Los valores de escritorio, tablet, móvil y movimiento reducido deben estar definidos donde difieran, sin imponer temas ni estados ajenos al alcance.
- **Exportación prevista:** los tokens deberán entregarse en un formato estructurado independiente del framework, como JSON, con nombre, tipo, valor o alias y unidad cuando corresponda. Incluir las referencias de los estilos tipográficos y valores compuestos usados. Documentar cómo los nombres de Figma se corresponden con los del archivo exportado y cómo se convierten las unidades, sin perder la relación áurea ni las excepciones justificadas.
- **Consumo posterior:** Architecture definirá el mecanismo de exportación y transformación, por ejemplo hacia variables CSS, para que React u otro framework JavaScript pueda usar los mismos valores. React se menciona como posible consumidor, no como stack ya elegido. No se da por hecha una exportación automática ni se impone ahora un plugin.
- **Comprobación del traspaso:** comparar la exportación con estilos y componentes del archivo visual; verificar alias, unidades, escalas, estados y excepciones. Registrar la versión del sistema/token exportado junto a la versión del diseño revisado para que Specification y el desarrollo partan de la misma base.

## Recursos y tratamiento

Inventario inicial inspeccionado el 2026-12-08, actualizado el 2026-12-09 con el conjunto de fuentes y la decisión de utilizar logos SVG. Los recursos existentes se referencian sin duplicarlos ni transformarlos. Las rutas SVG siguientes son ubicaciones previstas, todavía pendientes de entrega; no se presentan como archivos inspeccionados o existentes.

- **`logo-iso-small.svg` — fuente definitiva prevista:** ubicación esperada `stages/03-design/docs/logo-iso-small.svg`, pendiente de entrega. Se usará para el header, conservando la composición y el `viewBox` del vector autorizado. Área libre inicial de 16,94 px (`space/3`), revisable con la marca definitiva. Comprobar fondo, proporción y legibilidad al recibirlo; las dimensiones y el blanco opaco del PNG anterior no describen por anticipado al SVG.
- **`odiseo-final.svg` — fuente definitiva prevista:** ubicación esperada `stages/01-discovery/docs/odiseo-final.svg`, pendiente de entrega. Logo completo con casco y lema para las aplicaciones de marca que lo requieran. Preservar el vector autorizado, su proporción y sus colores; confirmar el tratamiento del fondo al recibirlo. No derivar un símbolo aislado mediante un recorte no revisado. El PNG existente no será la fuente de Figma.
- **[placeholder.png](../01-discovery/docs/placeholder.png):** 2506 × 1424 px, paisaje de columnas con marca centrada. Imagen estática del panel ambiental; mostrar composición completa, sin texto comercial encima. No es un recurso vacío a reemplazar por una imagen genérica pese a su nombre de archivo.
- **[foto-perfil.jpeg](../01-discovery/docs/foto-perfil.jpeg):** 360 × 402 px. Retrato circular al pie, recorte de rostro revisable. Alternativa textual «Ricardo Castillo»; si la composición final considera la imagen redundante con el nombre inmediato, documentar la decisión accesible sin duplicaciones innecesarias.
- **[video-ia-odiseo.mp4](../01-discovery/docs/video-ia-odiseo.mp4):** archivo real MP4 de 2.789.569 bytes, duración leída de 8,042 s, pista visual de 1264 × 720 px a 24 fps y una pista de audio. Diseñar reproducción siempre silenciada, sin control de volumen ni dependencia del audio. Se inspeccionaron fotogramas en 0, 2, 4, 6 y 7,625 s: guerrero en primer plano al inicio, encuadre más abierto a los 2 s, fundido hacia el casco a los 4 s y marca completa en el paisaje a los 6 y 7,625 s, coherente con el poster. Esto verifica la transformación muestreada, no la dirección del movimiento ni la fluidez de una reproducción continua. Ver P-02.
- **[logo-video.png](../01-discovery/docs/logo-video.png):** 1086 × 1448 px; material adicional señalado por Requirements. No sustituye al MP4 ni se incorpora como nueva variante obligatoria en esta propuesta.
- **[paleta-de-colores.jpeg](../01-discovery/docs/paleta-de-colores.jpeg):** 1600 × 2400 px. Fuente de los cinco colores de marca; no es un background de la página.
- **Fuentes Aspekta completas:** 20 pesos estáticos del 50 al 1000, en pasos de 50, en [OTF](docs/fonts/aspekta/otf/), [TTF](docs/fonts/aspekta/ttf/) y [WOFF2](docs/fonts/aspekta/webfonts/), además de la [TTF variable](docs/fonts/aspekta/variable/AspektaVF.ttf) y la [WOFF2 variable](docs/fonts/aspekta/variable/AspektaVF.woff2). Para la selección inicial se usarán los pesos reales 500 y 550; la disponibilidad completa permite revisar esa selección. Instalar/habilitar las fuentes necesarias para Figma y publicar solo los pesos que utilice el diseño.
- **Fuentes Cinzel seleccionadas:** [Regular](docs/fonts/cinzel/Cinzel-Regular.ttf) y [Medium](docs/fonts/cinzel/Cinzel-Medium.ttf). También existen SemiBold, Bold, ExtraBold y Black; no es necesario cargar todos los pesos para esta propuesta.

Los logos SVG definitivos conservarán los colores y fondos que contenga cada original autorizado; no se presume transparencia ni se fuerza una recoloración para igualar los tokens de interfaz. Si el contraste de una aplicación exige otra versión, se revisará un recurso autorizado antes de sustituirla. La presencia local de fuentes e imágenes no acredita una auditoría de sus licencias; conservar procedencia y confirmar derechos al preparar los recursos finales.

## Video, profundidad e interacciones

### M-01 — Video ambiental del hero

Con movimiento permitido, proponer una reproducción automática silenciada, en el propio panel y una sola vez cuando esté visible. La viabilidad de autoplay depende del navegador. No repetir en bucle ni reiniciar al volver a la sección. La imagen estática aparece desde el inicio; la descarga del video no bloquea lectura, CTA ni desplazamiento.

- **Poster/carga:** imagen visible y espacio reservado. La carga no muestra una pantalla sobre toda la página. No habilitar un control que no pueda actuar todavía.
- **Reproducción:** control visible «Pausar animación», con icono y texto, sobre una superficie sólida fuera del detalle visual. Al activarlo se conserva el fotograma actual.
- **Pausa por el visitante:** control «Reanudar animación»; no reanudar por scroll o por volver a la pestaña sin su intervención.
- **Pausa al salir del viewport:** evitar reproducción fuera de vista; al regresar, conservar la pausa y ofrecer reanudar. Una pausa por visibilidad no debe anular una pausa manual previa.
- **Autoplay bloqueado:** conservar imagen y ofrecer «Reproducir animación» manual. No mostrar un error comercial ni exigir instalar una aplicación.
- **Fin:** conservar el último fotograma si está correctamente renderizado y ofrecer «Volver a reproducir animación». Si no puede conservarse, usar la imagen alternativa.
- **Error de carga o reproducción:** volver a la imagen y al mensaje de indisponibilidad. No ofrecer una falsa reanudación ni reintentos automáticos permanentes.
- **Movimiento reducido, incluso si cambia durante la visita:** detener reproducción y mostrar la imagen; sin autoplay ni movimiento decorativo. No mostrar «Reanudar» en un estado que permanece estático por esa preferencia.
- **Efectos o scripting bloqueados:** imagen, contenido y contactos completos; no dejar un botón de pausa sin función.

El video es decorativo: la propuesta y la marca existen también en texto o recursos independientes. No colocar información de negocio exclusiva en el audio o en los fotogramas. La pista de audio del original exige confirmar el silencio en todas las variantes implementadas.

### M-02 — Profundidad en el hero y las seis etapas

La propuesta cumple el pedido de profundidad mediante perspectiva y planos decorativos con movimiento relativo. No basta una transición de opacidad. Parámetros iniciales para revisar en Figma, no una selección de tecnología:

- **Hero:** detrás del panel ambiental, plano de fondo a profundidad relativa −60 px y marco a 0; acento de recorrido a +24 px. Perspectiva orientativa de 1000 px, inclinación inicial del marco de hasta 3° y desplazamiento relativo de 16 px al entrar; al asentarse, marco a 0° y planos en reposo. El texto y las acciones permanecen frontales y estables.
- **Cada etapa E-01 a E-06:** plano posterior con la línea del recorrido a −48 px, placa decorativa a 0 y numeral a +24 px. Perspectiva orientativa de 1000 px. Al entrar desde el borde inferior, la placa pasa de una inclinación de 4° y desplazamiento vertical de 24 px a 0°/0 px; el plano posterior recorre como máximo 12 px y el numeral 32 px. Esas diferencias deben producir una profundidad visible sin superponer bloques.
- **Progresión:** transición entre la entrada del bloque en el 90 % de la altura del viewport y su llegada aproximadamente al 55 %. Después queda estable. Revisar los valores con bloques de altura variable; no fijar el scroll a estos porcentajes ni exigir completarlo para leer. Al regresar hacia arriba, el contenido sigue completo y se evita repetir entradas que distraigan.
- **Móvil con efectos disponibles:** conservar planos y perspectiva, con inclinación máxima de 2° y desplazamientos a la mitad. No interacción dependiente del puntero, giros por orientación del teléfono ni gestos adicionales.
- **Texto y controles:** se mantienen en el plano frontal, sin desenfoque ni giro. No se ocultan por una opacidad inicial de cero y no se desplazan al recibir foco. Los numerales grandes pueden ser decorativos porque cada etapa tiene un nombre textual completo.
- **Versión estable:** movimiento reducido, falta de soporte o fallo de efectos dejan todos los planos inmóviles y la lectura íntegra. Si no hay imágenes, continúan títulos, aportes, seis etapas, nombre profesional y contactos.

Sin scroll secuestrado, escenas fijadas, zoom de cámara a pantalla completa, desplazamiento horizontal obligatorio ni destellos. Los efectos no deciden si un contenido existe o puede recibir foco. La selección técnica y el control de rendimiento corresponden a Architecture y Specification.

Figma deberá mostrar, como mínimo, inicio, transición y reposo de una etapa representativa, la secuencia aplicada a las seis y la variante estable. Si el prototipo no puede reproducir fielmente la perspectiva, incluir estados y anotaciones explícitas; no presentar un simple fade como demostración de REQ-008. La coincidencia y fluidez reales se comprobarán tras implementar.

## Adaptación y accesibilidad

### Composición por ancho

- **1440 px — escritorio:** header en fila; hero en dos columnas; aportes en dos columnas; etapas en bloques verticales con título y contenido lado a lado; contacto amplio; pie en fila.
- **768 px — tablet:** header puede envolver sus enlaces; hero en una columna si texto y panel no caben cómodamente; aportes y etapas en una columna. No esperar a que el texto se solape para cambiar la disposición.
- **390 px — móvil principal:** header en dos filas; hero con CTA y correo antes del panel; etapas en una columna; CTA de ancho disponible; pie apilado. El video mantiene su proporción y sus controles fuera de áreas recortadas.
- **320 px — ancho mínimo de comprobación:** márgenes de 16,94 px (`space/3`), enlaces de navegación con espacio táctil, botones con texto envolvente y direcciones largas con salto. Sin scroll horizontal, recorte de títulos ni desaparición de controles.

Estos son anchos de revisión de NFR-001, no una imposición de breakpoints técnicos. La composición debe responder al contenido entre ellos. Con ampliación de texto al 200 %, los bloques crecen y se apilan; no reducir texto para sostener una altura fija. Revisar también la lectura a 320 px CSS en navegador.

### Condiciones transversales

- Un H1; H2 para aportes, recorrido y contacto; H3 para cada etapa. Las etiquetas de sus cuatro campos no crean una jerarquía artificial de títulos. Orden semántico y visual coincidentes.
- Usar enlace para navegación y destinos externos; botón para pausar o reproducir. Todas las acciones se operan por teclado y con foco visible. No añadir foco a elementos decorativos ni a bloques sin acción.
- Objetivo de diseño para zonas de toque de al menos 44 × 44 px y CTA de al menos 48 px de alto, con separación suficiente. Los enlaces dentro de párrafos conservan identificación textual y espacio de línea.
- Contraste mínimo de texto 4,5:1 o 3:1 para texto grande según el contrato; controles y foco 3:1 cuando corresponda. No confiar solo en color para distinguir enlaces o estados.
- Logo con alternativa «Odiseo» cuando es informativo; dentro del enlace de inicio, evitar anunciar dos veces el mismo nombre. Video y poster ambientales se tratan como decoración; la marca textual y el contenido comercial permanecen independientes.
- Control ambiental con nombre y estado coherentes, sin anuncios continuos de reproducción. El estado de error se comunica una vez; no anunciar cada fotograma ni el desplazamiento de planos al lector de pantalla.
- Si se bloquean video, imágenes ambientales o efectos por separado, siguen disponibles propuesta, siete aportes, seis etapas, identidad textual y contactos. No usar una pantalla de carga como paso obligatorio.
- La lectura y el contacto preceden a la descarga del video; reservar tamaño de imágenes y medio para evitar saltos. Conservar como contrato NFR-004: mediana de tres cargas sin caché por perfil Lighthouse, LCP ≤ 2,5 s y CLS ≤ 0,1, con configuración y resultados documentados al implementar.
- Conservar la matriz de NFR-006: Chrome, Firefox y Safari de escritorio, Safari iOS y Chrome Android, versiones estables registradas al verificar. La emulación de Figma no acredita compatibilidad ni accesibilidad en navegador.
- No agregar rastreo, captación propia ni integraciones por tomar elementos de las referencias. Los enlaces identifican los servicios externos antes de salir.

## Trazabilidad y revisión prevista

La revisión del diseño comprobará estas correspondencias sin sustituir las verificaciones futuras de implementación:

- **REQ-001 / HU-001:** S-01 identifica servicio, público, propuesta y CTA antes de S-03.
- **REQ-002 / HU-001 y HU-002:** S-02 contiene los siete aportes; S-03 explica contexto acumulado y revisión de cambios. X-01 hace explícita la relación entre skills, ejecutor de tareas Bash, proveedor de IA y responsabilidad profesional, sin prometer ahorro ni resultados medidos.
- **REQ-003 / HU-002 y HU-003:** E-01 a E-06 en orden y con cuatro campos por etapa; X-01 es un bloque visible entre Specification y Delivery que explica planificación, implementación, pruebas, revisión y correcciones. Comprobar que Figma lo incluya, que no aparezca como séptima etapa y que se entienda quién opera y aprueba las tareas.
- **REQ-004 / HU-004:** CTA con marca de WhatsApp y texto en hero y contacto; destinatario tomado de D-001; teclado, toque y alternativa por correo.
- **REQ-005 / HU-004:** correo visible, seleccionable y enlazado en S-04; acceso cercano desde S-01. Architecture resolverá la medida contra spam sin ocultar el canal a teclado o lector de pantalla.
- **REQ-006 / HU-005:** S-05 incluye retrato circular, nombre, frase profesional, atribución y ambos perfiles.
- **REQ-007 / HU-006:** panel de S-01 y M-01 definen MP4 real, alternativa, silencio, control, carga, bloqueo, error y movimiento reducido; verificar la secuencia visual según P-02.
- **REQ-008 / HU-006:** M-02 define perspectiva, tres planos, movimiento relativo en hero y seis etapas, versión móvil y versión estable; se demostrará visualmente en Figma y se comprobará en implementación.
- **NFR-001 y NFR-002:** retícula, tipografía, contrastes, controles, semántica y adaptación a 320/390/768/1440 px y texto al 200 %.
- **NFR-003 y NFR-004:** M-01/M-02, carga no bloqueante, tamaños reservados, controles estables y conservación de lectura/contacto sin recursos ambientales.
- **NFR-005:** destinos externos identificados y ausencia de captación propia; publicación requerida en `odiseo.ricardocastillo.com` con HTTPS, a resolver y comprobar en las etapas técnicas.
- **NFR-006:** conservar matriz de navegadores y variantes simplificadas. Figma describe el comportamiento esperado y no lo acredita como probado.
- **BR-001:** contenido sin resultados inventados; beneficios como objetivos sujetos a evaluación.
- **BR-002:** revisión y responsabilidad humana explícitas en aportes y en las seis etapas.
- **BR-003:** contacto y seguimiento comercial externos, sin simular envíos ni conversaciones realizadas.
- **BR-004:** sin cobro de seña ni publicación del porcentaje o de condiciones comerciales no confirmadas.
- **BR-005:** piloto sin afirmar lanzamiento, eficacia medida o plataforma de autoservicio.
- **BR-006:** identidad, idioma y recursos definidos, sin sustituciones silenciosas.

Comprobaciones realizadas en esta tarea: control de dependencias e integridad de Design; lectura de las entradas aprobadas y notas; inspección visual del logo horizontal, logo completo, poster, retrato y paleta; inventario y metadatos de archivos; muestreo de cinco fotogramas del MP4; cálculo de parejas de contraste; consulta textual de las referencias; verificación de enlaces locales del documento. El primer intento de decodificación estuvo limitado por el entorno restringido y se completó después con autorización para usar el decodificador local. En la revisión del 2026-12-09 se comprobó la precondición de Design, la presencia de los 20 pesos Aspekta en cada formato estático y de las fuentes variables, se calcularon las escalas áureas y se consultaron los metadatos de Heroicons en Figma. No se declaran pruebas de interfaz, enlaces externos de contacto, rendimiento, lector de pantalla, navegadores ni aprobación visual humana.

## Preparación del posterior trabajo en Figma

Este documento es el brief de entrada. La creación de Figma será una tarea posterior solicitada por Ricardo, antes de aprobar Design según el recorrido del README. Se utilizará el archivo existente de destino indicado por Ricardo y enlazado debajo; no crear uno nuevo por defecto.

- **Archivo de destino de Odiseo:** [Odiseo — Figma](https://www.figma.com/design/6wNp8U6CSDSywUqoDVFJzJ/Odiseo?node-id=0-1), facilitado por Ricardo el 2026-12-09. Clave del archivo: `6wNp8U6CSDSywUqoDVFJzJ`; página de referencia: `Odiseo Design System`, nodo `0:1`. La consulta de metadatos confirmó acceso de lectura a esa página y no devolvió elementos hijos. Al solicitar el diseño, utilizar este archivo para el sistema de diseño, los componentes, las vistas y el prototipo previstos; comprobar permisos de edición antes de escribir. Esta comprobación no acredita que el diseño esté creado ni que se hayan exportado tokens.
- **Biblioteca de origen de iconos:** [Heroicons — Community](https://www.figma.com/design/Pa1ubwYaBc4NINQa2qVSmz/Heroicons--Community-?node-id=0-1), página `Icons`, nodo `0:1`. Es la fuente para seleccionar y transferir componentes vectoriales; no es el destino de la onepage de Odiseo.

Al solicitarlo, preparar una propuesta editable que incluya:

1. **Composición completa:** frames principales de 1440 y 390 px de ancho, con todo el texto real y alturas según contenido; vistas de comprobación de 768 y 320 px para adaptación. Incluir el bloque X-01 «Del contexto a la ejecución» entre Specification y Delivery, con sus cuatro tareas, explicación del Bash y responsabilidades; conservar las seis etapas numeradas.
2. **Sistema de diseño:** definir tamaños, estilos tipográficos, márgenes, padding, retícula, colores, radios, efectos y componentes mediante variables, estilos y tokens, siguiendo la escala áurea documentada. Aspekta dispone de todos los pesos estáticos en TTF/OTF/WOFF2 y de versión variable; habilitar los necesarios en el entorno de Figma y registrar la selección final. Preparar la exportación de tokens con nombres, tipos, unidades, alias y versión para su consumo posterior en React u otro framework JavaScript, sin elegir todavía el stack ni el plugin de exportación.
3. **Componentes reutilizables:** navegación, CTA, enlaces, bloque de etapa, bloque de ejecución X-01, panel ambiental y bloque profesional, con auto layout y variantes pertinentes; capas con nombres claros y texto editable. No convertir la página en una imagen única.
4. **Recursos originales y biblioteca vectorial:** header con `logo-iso-small.svg` y logo completo `odiseo-final.svg` cuando se requiera; comprobar que ambos definitivos estén entregados antes de crear Figma. Incorporar poster, video, retrato y paleta referenciados, y transferir los componentes elegidos desde la biblioteca Heroicons de origen conservando sus vectores editables. Adjuntar o importar los archivos: una ruta local escrita en un prompt no concede acceso a otra herramienta.
5. **Estados:** CTA y enlaces con hover/focus/pressed; video en reproducción, pausa, fin, bloqueo, error y movimiento reducido; profundidad en entrada/transición/reposo y versión estable.
6. **Prototipo:** anclas, recorrido hacia contacto y representación de las acciones externas sin enviar mensajes. Mostrar la diferencia entre el flujo estándar y el de movimiento reducido; anotar lo que no pueda simularse fielmente.
7. **Revisión:** contrastar cada REQ con la propuesta; revisar legibilidad del header, encuadre del retrato, protagonismo del video, claridad de los cuatro campos por etapa, comprensión del bloque de ejecución X-01 y profundidad real percibida. Verificar la aplicación de la escala áurea y las excepciones documentadas, así como la correspondencia entre tokens, estilos y componentes. Registrar el enlace del destino, versión visual, versión de tokens y decisiones aceptadas en este documento.

No son entregables adicionales obligatorios de esta tarea ni se crean ahora componentes o archivos Figma. Los apoyos visuales posteriores se referenciarán sin reemplazar este documento madre; si se guardan materiales locales, usar `docs/` sin exigir nuevas subcarpetas.

## Pendientes, riesgos y revisión humana

- **P-01 — Propuesta visual y editorial:** revisar H1, tono, longitud del recorrido, combinación tipográfica, alternancia de superficies y video como panel separado. Son decisiones propuestas por esta etapa; Figma permitirá evaluarlas antes de aprobar Design.
- **P-02 — Revisión continua del MP4:** se verificaron metadatos y cinco fotogramas con transformación guerrero → marca y cierre coherente con el poster. El encuadre pasa de un primer plano a uno más abierto; ese muestreo no acredita la descripción de «avanzar hacia la cámara» de REQ-007. Revisar la reproducción continua y confirmar si el recurso expresa el movimiento pedido o necesita ajuste. No alterar el contrato aprobado para darlo por cumplido. También quedan por comprobar fluidez y reproducción silenciada en navegador; no bloquean este brief, pero sí la aceptación correspondiente del recurso definitivo.
- **P-03 — Recursos definitivos para Figma:** Aspekta ya está disponible en TTF, OTF y WOFF2 con todos los pesos estáticos y también en versión variable; falta verificar su habilitación en el entorno que creará el diseño. Aportar y comprobar `logo-iso-small.svg` y `odiseo-final.svg` antes de crear Figma; no usar los PNG como fuentes definitivas. Confirmar procedencia/permisos y la fuente del icono de WhatsApp. La biblioteca Heroicons está identificada; la selección de componentes se realizará en el trabajo visual.
- **P-04 — Impacto y rendimiento:** verificar en Figma la profundidad y en implementación la fluidez, la pista silenciada y NFR-004. Si hace falta simplificar en contextos limitados, conservar la variante de impacto para contextos capaces, como pide D-004 de Requirements. Retirar REQ-007 o REQ-008 del alcance general exige revisar el contrato.
- **P-05 — Correo y spam:** la ubicación accesible está definida; la medida técnica y su limitación quedan a Architecture. No se promete mantener secreta una dirección pública ni se añade una barrera visual para conocerla.
- **P-06 — Contrato documental y recursos mutables:** `contracts` está vacío: la aprobación protege el documento madre, no congela automáticamente los bytes de todas las imágenes y fuentes enlazadas. Si un recurso cambia, revisar su correspondencia con el diseño y los requisitos antes de utilizarlo como definitivo.

- **P-07 — Trabajo visual y entrega de tokens:** el [destino de Odiseo](https://www.figma.com/design/6wNp8U6CSDSywUqoDVFJzJ/Odiseo?node-id=0-1) ya está identificado y su página de referencia se pudo consultar; la falta de URL queda resuelta. Antes de crear elementos, comprobar permisos de edición. Sigue pendiente el trabajo posterior de especificar y revisar el sistema de diseño, exportar los tokens y documentar las excepciones dimensionales para el desarrollo. La biblioteca Heroicons permanece como origen de recursos, separada de este destino.

Ninguno de estos puntos habilita cambios a Requirements aprobado ni supone aprobación de este documento. La etapa queda en `in_review` para revisión humana; Figma y los ajustes aceptados deben incorporarse antes de decidir la aprobación de Design. No se avanzan Architecture, Specification ni ejecución técnica en esta tarea.

## Fuentes y registro de cambios

- **F1:** [REQUIREMENTS.md, 0.2.0](../02-requirements/REQUIREMENTS.md), entrada aprobada: REQ-001 a REQ-008, NFR-001 a NFR-006, BR-001 a BR-006 y decisiones D-001 a D-006.
- **F2:** [DISCOVERY.md, 0.3.0](../01-discovery/DISCOVERY.md), entrada aprobada de contexto: público, propuesta, alcance y responsabilidad profesional.
- **F3:** [NOTES.md de Design](docs/NOTES.md), referencias Tara, Typewave, Heroicons, fuentes y variante horizontal de header.
- **F4:** [Notes.md de Requirements](../02-requirements/docs/Notes.md), material de apoyo: contenido, metáfora del video, profundidad y siete aportes. Se interpreta dentro del contrato F1.
- **F5:** [README.md](../../README.md), flujo de preparación, revisión en Figma y posterior aprobación; [odiseo.settings.json](../../odiseo.settings.json), estados y dependencias.
- **F6:** [Typewave](https://typewave.blendmodes.com/), [Tara](https://tara.com/) y [Heroicons](https://heroicons.dev/), consulta del 2026-12-08 con alcance descrito en Referencias.
- **F7:** recursos originales enlazados en Inventario; dimensiones, duración y peso leídos localmente en la consolidación inicial. Inventario de Aspekta actualizado el 2026-12-09 por archivos locales y CSS de la versión variable. Los logos SVG son recursos futuros solicitados, no inspeccionados todavía. La referencia a contraste de WCAG 2.2 y el protocolo de calidad se conservan desde F1, sin afirmar una auditoría integral ni cumplimiento medido de la página.
- **F8:** correcciones directas de Ricardo del 2026-12-09: conjunto de pesos Aspekta; proporción áurea para medidas y tipografía; sistema de diseño en Figma exportable a tokens para React u otro framework JavaScript; biblioteca [Heroicons en Figma](https://www.figma.com/design/Pa1ubwYaBc4NINQa2qVSmz/Heroicons--Community-?node-id=0-1); fuentes definitivas de logos en SVG y uso de un archivo de destino existente, concretado después en F10.
- **F9:** consulta de metadatos de la biblioteca Heroicons el 2026-12-09: página `Icons`, nodo `0:1`, con componentes Micro, Mini, Outline y Solid. No se importaron componentes ni se modificó Figma.
- **F10:** [archivo de destino Odiseo en Figma](https://www.figma.com/design/6wNp8U6CSDSywUqoDVFJzJ/Odiseo?node-id=0-1), compartido por Ricardo el 2026-12-09. Consulta de metadatos del nodo `0:1`: página `Odiseo Design System`, sin elementos hijos en la respuesta. Verificación de lectura; no se crearon ni modificaron elementos y no se comprobaron permisos de edición.
- **F11:** aclaración de Ricardo del 2026-12-09: hacer visible en la presentación la capacidad del Bash para coordinar tareas; observación de que el brief solo incluía una nota genérica de implementación. Se concreta como bloque X-01 dentro del alcance de REQ-002 y REQ-003.
- **F12:** [runtime de tareas](../../scripts/runtime.py), [prompt de planning](../../templates/ai-private/prompts/PLANNING.md) y [prompt de implementación](../../templates/ai-private/prompts/FEATURE.md): referencias internas de la capacidad descrita y de sus controles. No son evidencia de resultados comerciales ni de un proyecto implementado mediante la página.

- **0.4.0 — 2026-12-09:** ampliación de la nota entre Specification y Delivery al bloque visible X-01 «Del contexto a la ejecución»: planificación, implementación, pruebas, revisión/correcciones y responsabilidades de skills, Bash e intervención profesional. Actualizados flujo, componente, trazabilidad y pedido posterior a Figma; se conservan las seis etapas y los contratos aprobados.
- **0.3.1 — 2026-12-09:** incorporación del archivo Figma de destino compartido por Ricardo, con clave y nodo de referencia; comprobación de metadatos y cierre del pendiente de URL. Se mantiene pendiente la creación y revisión del diseño y la exportación de tokens.
- **0.3.0 — 2026-12-09:** revisión solicitada por Ricardo: inventario completo de Aspekta y disponibilidad TTF/OTF, escalas áureas de tipografía y medidas, composición proporcional y fundamentos exportables como tokens, referencia de biblioteca Heroicons verificada por metadatos, logos SVG definitivos pendientes de entrega y referencia de destino Figma pendiente de URL. Se conservan los contratos aprobados y la revisión humana.
- **0.2.0 — 2026-12-08:** consolidación desde Requirements aprobado, Discovery, notas y recursos; estructura, textos propuestos, seis etapas con cuatro campos, contactos, sistema visual, adaptación, estados del medio y profundidad 3D. Inventario con rutas reales, contrastes calculados, trazabilidad completa y preparación para Figma. Limitaciones de inspección y revisión humana explícitas. Retiro del marcador de plantilla.
- **0.1.0:** plantilla inicial.
