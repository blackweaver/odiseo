# Seguridad y privacidad

- No escribir claves ni tokens en settings, prompts, stages o código.
- Mantener secretos en el entorno o gestor de secretos correspondiente.
- Usar datos sintéticos en ejemplos y evidencias compartidas.
- No incluir .env, sesiones o logs en el contexto de un proveedor por defecto.
- Revisar los datos antes de copiar evidencias a Delivery.
- Ignorar archivos en Git no evita que Google Drive los sincronice ni impide la lectura local.
- El directorio del proyecto está en Google Drive: no usar .ai-private como almacén de secretos.
- Validar datos de entrada y permisos en backend; documentar amenazas y mitigaciones aplicables.
