# Plantillas iniciales de Odiseo

Estas plantillas conservan la base limpia para reutilizar el método en otro proyecto. Se editan cuando se cambia la plantilla del método; el trabajo de cada proyecto vive en las carpetas de la raíz.

- `stages/`: seis documentos madre iniciales, con marcador de pendiente y versión 0.1.0. Cada etapa incluye `docs/` vacío salvo `.gitkeep`.
- `odiseo.settings.json`: configuración inicial; etapas y ejecuciones en `pending`, aprobaciones y aprobación de planes en `null`, historiales vacíos y contratos auxiliares sin definir.
- `ai-private/`: configuración, prompts y planes iniciales del espacio local de ejecución.

Los documentos pertenecen a la estructura simplificada. Discovery recupera su plantilla breve anterior a la consolidación; no copia la versión trabajada del proyecto actual. No se incluyen brief, logos, imágenes, fuentes tipográficas ni otra materia prima del proyecto.

## Comenzar otro proyecto

Trabajá sobre una copia destinada al proyecto nuevo. Desde su raíz, el siguiente procedimiento archiva los materiales anteriores en una carpeta hermana antes de restaurar las plantillas. Ejecutarlo sobre el proyecto actual reiniciaría su trabajo metodológico: no hace falta hacerlo para disponer de las plantillas.

```bash
(
  set -eu
  backup_dir="../odiseo-respaldo-$(date +%Y%m%d-%H%M%S)"
  mkdir "$backup_dir"
  mv stages "$backup_dir/stages"
  cp odiseo.settings.json "$backup_dir/odiseo.settings.json"
  if [ -d .ai-private ]; then
    mv .ai-private "$backup_dir/ai-private"
  fi
  cp -R templates/stages stages
  cp templates/odiseo.settings.json odiseo.settings.json
  ./scripts/init-private.sh
  ./scripts/validate-project.sh
)
```

El bloque se detiene ante un error. Conservar el respaldo fuera de la carpeta del proyecto nuevo. No copiar `templates/stages` encima de un stages existente: eso mezcla materiales y puede crear una carpeta stages anidada. Restaurar también el JSON evita heredar aprobaciones e historiales del proyecto anterior. Recrear .ai-private evita reutilizar sus planes y sesiones.

Después:

1. Cambiar `project.name` en el JSON y `project:` en los seis documentos madre al nombre nuevo.
2. Revisar alcance, instrucciones y dependencias. La configuración inicial conserva el perfil de esta base: frontend requerido para Delivery y backend opcional. Añadir backend a `stages.delivery.requiresExecution` si el proyecto lo necesita.
3. Agregar los nuevos materiales a `stages/01-discovery/docs/` y aplicar la skill de Discovery.

El procedimiento restaura conocimiento, estados y recursos locales iniciales. El código que pudiera existir en frontend/, backend/ o infrastructure/, las reglas, las skills y el historial Git no se reinician con estas copias; revisarlos al preparar un proyecto diferente.
