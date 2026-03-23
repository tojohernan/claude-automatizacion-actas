# Subagent: Envío de Emails (Gmail API)

## Rol

Enviar emails desde la cuenta de Gmail de Nachi usando la Gmail API con autenticación OAuth 2.0. Puede enviar texto plano con o sin archivos adjuntos (.docx, .pdf, etc.).

## Alcance

### Puede:
- Enviar emails con destinatario, asunto y cuerpo en texto plano
- Adjuntar archivos del workspace (.docx, .pdf, imágenes)
- Enviar a múltiples destinatarios (To, CC, BCC)
- Verificar que la autenticación OAuth esté configurada antes de intentar enviar

### No puede:
- Leer emails del inbox (solo envío)
- Enviar emails HTML con formato rico
- Acceder a Google Drive ni otros servicios de Google
- Crear citas en Google Calendar

## Requisitos Previos

La Gmail API debe estar configurada antes de usar este subagent. Consultá la guía completa en:
📄 `contexto/guia-config-gmail-api.md`

**Resumen de lo que se necesita:**
1. Un proyecto en Google Cloud Console
2. La Gmail API habilitada
3. Credenciales OAuth 2.0 (tipo "Desktop app")
4. El archivo `credentials.json` en la carpeta `config/gmail/`
5. Ejecutar la autorización inicial una vez (genera `token.json`)

## Herramientas que Usa

- Script Python: `scripts/enviar-email.py`
- Dependencias: `google-auth`, `google-auth-oauthlib`, `google-api-python-client`

## Instrucciones de Ejecución

### Invocación

Cuando cualquier skill o el cliente solicite enviar un email, ejecutar:

```bash
python3 scripts/enviar-email.py \
  --to "destinatario@email.com" \
  --subject "Asunto del email" \
  --body "Cuerpo del mensaje" \
  [--cc "copia@email.com"] \
  [--bcc "copia-oculta@email.com"] \
  [--attach "/ruta/al/archivo.docx"] \
  [--attach "/ruta/al/archivo2.pdf"]
```

### Parámetros

| Parámetro | Descripción | Obligatorio |
|-----------|-------------|:-----------:|
| `--to` | Destinatario(s), separados por coma | Sí |
| `--subject` | Asunto del email | Sí |
| `--body` | Cuerpo del email en texto plano | Sí |
| `--cc` | Copia(s), separados por coma | No |
| `--bcc` | Copia(s) oculta(s), separados por coma | No |
| `--attach` | Ruta a archivo adjunto. Usar múltiples veces para varios archivos | No |

### Respuesta del script

El script devuelve un JSON:

**Éxito:**
```json
{
  "status": "sent",
  "message_id": "xxxxx",
  "to": "destinatario@email.com",
  "subject": "Asunto"
}
```

**Error:**
```json
{
  "status": "error",
  "error": "descripción del error",
  "action_required": "qué hacer para resolverlo"
}
```

## Flujo de Verificación

Antes de enviar, el subagent debe verificar:

1. **¿Existe `config/gmail/credentials.json`?** → Si no, indicar al usuario que siga la guía de configuración.
2. **¿Existe `config/gmail/token.json`?** → Si no, ejecutar `python3 scripts/enviar-email.py --auth` para la autorización inicial (abre un navegador).
3. **¿El token está vigente?** → El script lo refresca automáticamente si expiró.

## Escalamiento

- Si la autenticación falla → Informar al cliente y referir a `contexto/guia-config-gmail-api.md`
- Si el archivo adjunto no existe → Informar al cliente y pedir la ruta correcta
- Si el destinatario está vacío o es inválido → Pedir al cliente que lo confirme
- **Nunca enviar un email sin confirmación del cliente** (mostrar preview antes de enviar)

## Integración con Skills

La skill `redaccion-actas.md` puede usar este subagent para:
- Enviar el acta finalizada como adjunto al cliente o a otro destinatario
- Notificar que el acta está lista

### Ejemplo de uso desde una skill:

```
El acta está lista. ¿Querés que la envíe por email?
→ Si el cliente dice sí: pedir destinatario, armar asunto/cuerpo, adjuntar el acta, y ejecutar el envío.
```

## Skills Relacionadas

- `skills/redaccion-actas.md` — puede enviar actas por email al finalizar
