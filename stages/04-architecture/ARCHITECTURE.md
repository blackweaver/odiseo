---
project: odiseo-project
stage: architecture
status: in_review
version: 0.3.1
workflow_version: 1.0.0
---

# ARCHITECTURE

## Propósito, alcance y entradas

Define la arquitectura candidata para la onepage de Odiseo e integra la venta del producto digital «Cerebro» mediante Gumroad como extensión solicitada. Esta decisión describe los límites técnicos y las condiciones de integración. La compra debe incorporarse también al alcance aprobado de Requirements y Design antes de Specification.

Entradas contractuales: [REQUIREMENTS.md 0.2.1](../02-requirements/REQUIREMENTS.md), aprobado; y [DESIGN.md 0.7.0](../03-design/DESIGN.md), aprobado. Material técnico y de producto: [NOTES.md](docs/NOTES.md), los prototipos de [hero](docs/hero-prototype/index.html) y [header](docs/header-prototype/index.html), y los bocetos responsive de `docs/bocetos/`.

**Cambio de alcance pendiente:** Requirements excluye tienda y pagos; Design todavía no define el CTA «Comprar Cerebro» como una compra en línea. El pedido más reciente establece Gumroad como checkout y entrega del ZIP. Antes de especificar o implementar el módulo, Requirements y Design deben actualizarse y aprobarse con este alcance. El nombre del producto está definido como «Odiseo Cerebro» y el precio como U$S 500. La URL real de Gumroad y los datos del ZIP siguen pendientes.

## Arquitectura de la onepage

### Componentes y límites

- **Sitio público:** aplicación React con Next.js, generada estáticamente cuando el contenido sea estable. Renderizar contenido y navegación en HTML semántico; usar componentes por sección y datos de contenido separados de la presentación, de modo que una futura traducción al inglés no exija reescribir estructura/estilos. Español es el idioma inicial. El uso de Next.js/React procede de la decisión técnica expresada en NOTES.md; no se deduce de Requirements ni selecciona proveedor de hosting.
- **Navegación:** una página con anclas a secciones, navegación normal del navegador y sin dependencia de JavaScript para llegar al contenido. Mantener identificadores estables, títulos jerárquicos y foco visible al navegar por teclado.
- **Presentación:** CSS para transiciones simples y GSAP para coreografías complejas o movimiento 3D indicados por Design/prototipos. Cargar GSAP solo en cliente y cuando la sección necesite animación. Activar movimiento al entrar la sección en viewport; evitar inicializar trabajo fuera de pantalla. La animación nunca oculta ni bloquea el contenido.
- **Mejora progresiva:** el contenido, los contactos y enlaces permanecen utilizables sin JavaScript, video o GSAP. Respetar `prefers-reduced-motion`; en ese caso sustituir video por imagen estática y omitir movimiento decorativo de profundidad. Video con pausa/reanudación accesible si se reproduce automáticamente; no descargarlo antes de que aporte valor visual. Aplicar tamaños responsivos de Design y controles NFR-001 a NFR-006.
- **SEO:** metadatos, título, descripción, URL canónica, Open Graph, sitemap y robots coherentes con el contenido publicado; contenido principal disponible en HTML inicial. No prometer posiciones de búsqueda: se puede implementar higiene técnica, pero el ranking depende de factores externos. Evitar metadatos dinámicos si no hay datos dinámicos.
- **Recursos:** mantener logos, fuentes, imágenes y video bajo inventario del proyecto, optimizados y servidos desde el sitio/CDN del hosting elegido. Confirmar licencia/uso de fuentes antes de empaquetar. El contenido comercial no debe depender del video. No cargar analytics ni trackers: quedan fuera del alcance aprobado.
- **Prototipos de sección:** los prototipos HTML/CSS/JS sirven como referencia revisable de comportamiento visual; no son módulos de producción ni establecen API entre sí. Las transiciones finales deben corresponder a Design aprobada. NOTES.md propone un prototipo auditado por sección; faltan prototipos de las restantes secciones. No se crean carpetas vacías ni se bloquea el documento arquitectónico por ellas; Specification debe resolver si cada prototipo es evidencia necesaria antes de cerrar sus tickets visuales.

### Stack y alternativas

**Candidato de frontend:** React + Next.js, con generación estática del contenido público y capacidades de renderizado del framework disponibles si una sección requiere metadatos o contenido futuro. Es consistente con NOTES.md y ofrece HTML inicial para contenido/SEO. Se mantienen CSS y GSAP según el nivel de animación. No se agregan otras librerías de interfaz sin necesidad demostrada.

Alternativas consideradas: HTML/CSS/JS sin framework reduce dependencias para una onepage, pero contradice la preferencia explícita de NOTES.md y exigiría resolver por separado el pipeline de componentes/contenido; React sin Next cubre interacción pero requiere definir por separado prerender/metadata y publicación. Se recomienda el candidato Next.js por ajuste a la decisión documentada, sujeto a confirmar versión, estrategia de build, runtime y compatibilidad del hosting en Specification. No se selecciona proveedor de hosting, CDN ni función serverless.

## Publicación y operación

- Destino requerido: `odiseo.ricardocastillo.com`, por HTTPS. La propiedad/control DNS y el acceso de publicación no están acreditados en los documentos consultados; deben verificarse antes de fijar el pipeline.
- Desplegar artefactos versionados desde el repositorio con compilación reproducible y revisión previa al despliegue. El hosting debe servir el sitio estático, TLS, redirecciones/cabeceras de seguridad y purga de caché. La elección entre hosting estático, runtime Next o proveedor concreto queda pendiente de verificar contra dominio, build y eventual backend.
- No se requiere backend para el alcance aprobado de presentación/contacto. Los enlaces externos abren WhatsApp, correo y LinkedIn; no hay recepción propia de formularios ni recolección de datos.
- Operación: vigilar disponibilidad del dominio y errores de publicación; conservar un procedimiento de rollback a una versión publicada anterior. No registrar información personal innecesaria.

## Integraciones, datos y límites

### Alcance aprobado

Integraciones de salida: WhatsApp (`+598 98305205`), correo (`abcdise@gmail.com`) y LinkedIn confirmados en los materiales de Requirements/Design. No hay backend de contacto, cuentas, panel, analítica, registro, pagos del servicio ni proveedor de IA. Los destinos externos son responsabilidad de sus respectivos servicios. Aplicar mitigación proporcionada contra exposición del correo a spam sin ocultar el canal alternativo.

### Venta del producto digital «Cerebro» mediante Gumroad

#### Objetivo y límites solicitados

- El producto es una descarga digital de pago único. El ZIP contendrá software, configuraciones de agentes, instrucciones y documentación. Gumroad alojará y entregará el archivo.
- La web mostrará el nombre «Odiseo Cerebro», la descripción, el precio U$S 500 (USD), el resumen del contenido y los requisitos reales de uso. Solo la URL del producto sigue como dato pendiente.
- El sitio usará un enlace directo al producto de Gumroad como acción principal «Comprar y descargar». La captura de pago, el procesamiento, el recibo y el enlace de descarga quedan dentro de Gumroad.
- La web no recopilará datos bancarios o de tarjeta, no alojará el ZIP y no verificará compras mediante clics, parámetros de URL o callbacks controlados por JavaScript.
- Para este módulo se solicita una integración sin backend ni webhooks. El checkout y la entrega se hacen fuera del sitio en Gumroad.
- Los retiros a la cuenta Itaú Uruguay se configuran en los ajustes de pagos de Gumroad. No requieren código de la web. La ayuda oficial consultada enumera Uruguay para depósitos bancarios locales en UYU; Ricardo debe confirmar que Itaú y su cuenta aparecen como opción disponible en sus ajustes antes de publicar. La documentación pública no verifica una cuenta particular.

#### Componentes y comportamiento

1. **Contenido de producto en la web:** configurar de forma centralizada el nombre «Odiseo Cerebro», la descripción, el precio 500 y la moneda USD, el resumen de lo incluido, los requisitos externos confirmados y el permalink de Gumroad. No duplicar estos valores en componentes. Specification determinará la ubicación concreta de esa configuración.
2. **Enlace de compra:** priorizar un enlace HTML directo a la URL real del producto. Debe funcionar sin JavaScript e iniciar el flujo de compra alojado por Gumroad. El checkout continúa en Gumroad, no se procesa dentro del sitio. No inventar un permalink. Mientras falte la URL, conservarla como dato pendiente centralizado y no publicar un botón con destino ficticio.
3. **Widget opcional:** utilizar Overlay o Embed oficial solo si Design lo requiere. Cargar el script oficial una sola vez y conservar un enlace directo alternativo que siga funcionando si el script no carga.
4. **Texto de entrega:** mostrar junto al CTA: «Pago seguro con Gumroad. Recibís el enlace de descarga por email después de comprar». La entrega se completa en el flujo de Gumroad y mediante el recibo que recibe el comprador.
5. **Datos y seguridad:** no agregar formularios de pago propios, almacenamiento de órdenes, endpoints, webhooks, campos de tarjeta, ni incluir el ZIP en los archivos públicos del sitio. No mostrar un estado de compra aprobada desde la página de retorno, un clic o un parámetro de URL.
6. **Accesibilidad y adaptación:** conservar el sistema visual, los componentes y el sistema de idiomas existente si lo hubiera. El enlace debe tener nombre accesible, funcionar con teclado, mostrar foco visible, mantener contraste suficiente y adaptarse a móvil y escritorio.
7. **Información comercial:** no inventar compatibilidad, dependencias, licencias, soporte, garantías ni políticas de reembolso. Mantener lo que falte como pendiente.

El nombre y el precio del producto están definidos como «Odiseo Cerebro» y U$S 500. Specification debe incorporar el permalink real de Gumroad cuando esté disponible y mantenerlo como dato pendiente hasta entonces. No habilitar un enlace de compra funcional con una URL ficticia.

#### Preparación y verificación futura

- En Gumroad se debe crear un producto digital de pago único, cargar y revisar el ZIP, configurar el precio, establecer la cuenta de retiro, revisar la página de producto y publicarla. Estas acciones de cuenta no forman parte del código de la web.
- Verificar el flujo con la compra de prueba oficial de Gumroad, con la sesión del creador. No usar una tarjeta propia para generar una venta real. La compra de prueba permite revisar el checkout, el recibo y la descarga sin cobrar.
- Comprobar el enlace final desde el sitio y revisar la sección en móvil y escritorio, con y sin JavaScript si se usa un widget. Si el acceso al producto no está disponible, la prueba de compra y descarga queda pendiente y debe indicarse en la entrega.
- No desplegar dentro del alcance de Architecture o Specification. La publicación queda sujeta a revisión humana.

Documentación oficial consultada el 2026-12-17:

- [Integrating Gumroad into websites](https://gumroad.com/help/article/44-build-gumroad-into-your-website), enlaces directos, Overlay, Embed y script oficial.
- [Adding a product](https://gumroad.com/help/article/149-adding-a-product), producto digital, precio, contenido, URL y publicación.
- [How Gumroad works for customers](https://gumroad.com/help/article/282-how-do-purchases-work-for-my-customers), recibos y entrega del enlace de descarga.
- [Testing a purchase](https://gumroad.com/help/article/62-testing-a-purchase), compra de prueba sin cargo.
- [Getting paid by Gumroad](https://gumroad.com/help/article/13-getting-paid), métodos de retiro y países/monedas disponibles.

Estos documentos describen el producto y la ayuda pública de Gumroad en la fecha consultada. La URL real, la disponibilidad del ZIP, el derecho de distribución y la elegibilidad de la cuenta de retiro deben confirmarse antes de publicar.

## Preguntas y decisiones pendientes

1. **Alcance:** Requirements y Design excluyen o no definen el flujo de compra en línea. Actualizarlos para incluir la venta digital, el CTA a Gumroad, el texto de entrega y sus estados visuales. Aprobar los documentos actualizados antes de Specification.
2. **Producto:** confirmar la versión del ZIP, su contenido y los derechos de distribución. La disponibilidad del archivo debe comprobarse antes de publicar.
3. **URL:** agregar el permalink real del producto Gumroad cuando esté publicado. No habilitar el CTA hasta tener el enlace correcto.
4. **Uso y condiciones:** confirmar sistemas compatibles, requisitos y dependencias reales, licencia, soporte, límites del producto y política de reembolso. No inferirlos del contenido del sitio.
5. **Cuenta Gumroad:** confirmar en Payments settings que el perfil puede publicar y configurar depósitos bancarios en Uruguay y que la cuenta Itaú aparece como destino aceptado. La tabla pública de Gumroad indica UYU para Uruguay, pero no acredita elegibilidad de Itaú o de una cuenta específica.
6. **Pruebas:** realizar una compra de prueba oficial después de cargar el ZIP y configurar el producto. Revisar checkout, email de recibo, descarga y datos presentados. No usar un cobro real propio para probar.
7. **Diseño e idiomas:** revisar el bloque de compra en los prototipos aprobados y confirmar el texto en el sistema de idiomas, si existe.

La arquitectura candidata puede cerrarse sin implementar el producto, pero el módulo no está listo para convertirse en tickets hasta que se aprueben el alcance y los datos de producto pendientes.

## Registro de cambios y fuentes

- **F1:** [REQUIREMENTS.md 0.2.1](../02-requirements/REQUIREMENTS.md), contrato aprobado; alcance de la onepage, calidad, accesibilidad, contactos y publicación. Su alcance actual excluye tienda y pagos.
- **F2:** [DESIGN.md 0.7.0](../03-design/DESIGN.md), contrato aprobado; dirección visual responsive, contenido, movimiento, tipografía y CTA «Comprar Cerebro» aún sin flujo de pago definido.
- **F3:** [NOTES.md](docs/NOTES.md), decisiones visuales y solicitud vigente de vender «Odiseo Cerebro» por U$S 500 mediante Gumroad. La solicitud actual reemplaza la exploración anterior de Wise.
- **F4:** prototipos de hero y header y bocetos en docs/; referencias visuales/funcionales, no prueba de producción ni contrato de pago.
- **F5:** fuentes oficiales de Gumroad listadas en «Venta del producto digital Cerebro mediante Gumroad», consultadas el 2026-12-17. Describen capacidades públicas; no verifican la elegibilidad de la cuenta de Ricardo ni el destino Itaú.
- **0.3.1 — 2026-12-17:** Ricardo confirma el nombre «Odiseo Cerebro» y el precio U$S 500; queda pendiente la URL real del producto.
- **0.3.0 — 2026-12-17:** se integra el módulo de producto digital con checkout y entrega alojados en Gumroad. La URL del producto y los datos del ZIP quedan pendientes, y Requirements/Design deben actualizarse antes de Specification.
- **0.2.0 — 2026-12-17:** arquitectura candidata de la onepage y evaluación condicional de compra por Wise. La propuesta Wise queda reemplazada por Gumroad en la revisión 0.3.0.
- **0.1.0:** plantilla inicial pendiente.
