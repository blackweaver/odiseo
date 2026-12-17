# Elementos a considerar en al arquitectura

## Animaciones

- Dentro de nuestra carpeta docs está el diseño final aprobado para desktop, tablet y mobile.
- Todas las animaciones simples serán realizadas con CSS.
- Todas las animaciones complejas que requieran movimientos, 3D y deformaciones complejas estarán hechas con GSAP (como los prototipos)
- El frontend será hecho con React + Next: Excelente soporte para SSR, SSG e ISR (regeneración estática incremental), además de una API nativa para gestionar metadatos dinámicos (Metadata API).
- Haremos hincapié en el SEO de la página para motores de búsqueda. Debe ser perfecto para aparecer en los primeros resultados.
- Cada sección tendrá un prototipo auditado realizado con HTML, CSS y JAVASCRIPT para que el desarrollo final sea más preciso.
- Ahora solo hay dos prototipos pero puedes crear carpetas vacías para cada uno de los restantes, los iré completando, pero todos tendrán la misma tónica.
- Ten presente que la navegación es vertical con anclas y que al llegar a cada sección se dispararán las animaciones de cada sección que aparecen en los prototipos.

## Comprar Cerebro

### Gumroad y descarga del producto

Solicitud vigente del 2026-12-17. Reemplaza la exploración anterior de Wise.

- Producto digital de pago único: «Odiseo Cerebro», con un ZIP de software, configuraciones de agentes, instrucciones y documentación.
- Precio confirmado: U$S 500 (USD). URL del producto Gumroad pendiente. No inventar un enlace funcional.
- Gumroad aloja el ZIP, procesa el pago y envía el enlace de descarga al comprador por email. La web enlaza al producto y checkout oficial y no recopila datos de pago.
- Centralizar nombre, descripción, precio, resumen del contenido, requisitos reales y URL del producto en la configuración del producto.
- Priorizar enlace directo sin JavaScript. Usar widget oficial solo si Design lo requiere y conservar un enlace alternativo.
- No agregar backend, webhooks, ZIP público ni mensajes de compra aprobada basados en clics o parámetros de URL.
- Los retiros a Itaú Uruguay se configuran en Gumroad. Confirmar elegibilidad y moneda en los ajustes de la cuenta antes de publicar.
- Usar la compra de prueba oficial, sin efectuar un cobro real propio. Revisar diseño responsive, teclado, foco, contraste y sistema de idiomas si existe.

Antes de Specification, confirmar el alcance en Requirements y Design, el ZIP, la URL, los requisitos/dependencias, la licencia y el soporte.

## Importante

Para el flujo Gumroad solicitado, la web se mantiene como frontend y el pago y la entrega ocurren en Gumroad. Si se pide después verificar compras o entregar el ZIP desde el sitio, revisar esta decisión de arquitectura antes de especificarlo.
