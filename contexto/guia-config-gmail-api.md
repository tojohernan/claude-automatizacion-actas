# Guía de Configuración — Gmail API con OAuth 2.0

Esta guía te permite configurar el envío de emails desde Claude Code usando la cuenta de Gmail de Nachi.

---

## Paso 1: Crear un proyecto en Google Cloud Console

1. Andá a [console.cloud.google.com](https://console.cloud.google.com/)
2. Iniciá sesión con la cuenta de Gmail que vas a usar (igarciafino@gmail.com)
3. Hacé clic en **"Seleccionar proyecto"** → **"Proyecto nuevo"**
4. Nombre: `claude-code-nachi` (o el que prefieras)
5. Hacé clic en **"Crear"**

## Paso 2: Habilitar la Gmail API

1. En el proyecto recién creado, andá al menú hamburguesa → **"APIs y servicios"** → **"Biblioteca"**
2. Buscá **"Gmail API"**
3. Hacé clic en **"Habilitar"**

## Paso 3: Configurar la pantalla de consentimiento OAuth

1. Andá a **"APIs y servicios"** → **"Pantalla de consentimiento de OAuth"**
2. Seleccioná **"Externo"** (no importa, porque solo lo vas a usar vos)
3. Completá:
   - Nombre de la app: `Claude Code Email`
   - Email de asistencia: tu email
   - Email del desarrollador: tu email
4. Hacé clic en **"Guardar y continuar"**
5. En **"Permisos"** (Scopes), agregá:
   - `https://www.googleapis.com/auth/gmail.send`
6. Guardá y continuá
7. En **"Usuarios de prueba"**, agregá tu email (igarciafino@gmail.com)
8. Guardá

## Paso 4: Crear credenciales OAuth 2.0

1. Andá a **"APIs y servicios"** → **"Credenciales"**
2. Hacé clic en **"+ Crear credenciales"** → **"ID de cliente de OAuth"**
3. Tipo de aplicación: **"App de escritorio"** (Desktop app)
4. Nombre: `claude-code-desktop`
5. Hacé clic en **"Crear"**
6. **Descargá el archivo JSON** (botón de descarga)

## Paso 5: Ubicar el archivo de credenciales

1. Renombrá el archivo descargado a `credentials.json`
2. Movelo a la carpeta del proyecto:

```bash
mkdir -p config/gmail
mv ~/Downloads/client_secret_*.json config/gmail/credentials.json
```

> ⚠️ **IMPORTANTE**: Este archivo contiene datos sensibles. Nunca lo subas a un repositorio público. Ya está incluido en `.gitignore`.

## Paso 6: Instalar dependencias de Python

```bash
pip3 install google-auth google-auth-oauthlib google-api-python-client
```

## Paso 7: Autorizar por primera vez

Ejecutá este comando:

```bash
python3 scripts/enviar-email.py --auth
```

Esto va a:
1. Abrir el navegador con la pantalla de consentimiento de Google
2. Pedirte que inicies sesión y autorices la app
3. Generar un archivo `config/gmail/token.json` que se usará para futuros envíos

Deberías ver algo así:
```json
{
  "status": "authenticated",
  "email": "igarciafino@gmail.com",
  "message": "Autenticación exitosa. Token guardado en config/gmail/token.json"
}
```

## Paso 8: Probar el envío

```bash
python3 scripts/enviar-email.py \
  --to "igarciafino@gmail.com" \
  --subject "Test desde Claude Code" \
  --body "Si estás leyendo esto, la configuración funciona correctamente."
```

---

## Solución de Problemas

| Problema | Solución |
|----------|----------|
| `credentials.json no encontrado` | Verificá que el archivo esté en `config/gmail/credentials.json` |
| `Token expiró` | Eliminá `config/gmail/token.json` y ejecutá `--auth` de nuevo |
| `Faltan dependencias` | Ejecutá `pip3 install google-auth google-auth-oauthlib google-api-python-client` |
| `Error 403: access_denied` | Verificá que tu email esté como usuario de prueba en la pantalla de consentimiento |
| `Error 400: redirect_uri_mismatch` | Verificá que el tipo de credencial sea "App de escritorio" |

## Seguridad

- El archivo `credentials.json` nunca se comparte ni se sube a repositorios
- El archivo `token.json` contiene el token de acceso y refresh token — mismo tratamiento
- El scope `gmail.send` solo permite **enviar** emails, no leerlos ni eliminarlos
- En cualquier momento podés revocar el acceso desde [myaccount.google.com/permissions](https://myaccount.google.com/permissions)
