#!/usr/bin/env python3
"""
Envío de emails vía Gmail API con OAuth 2.0.
Uso: python3 scripts/enviar-email.py --to "dest@email.com" --subject "Asunto" --body "Texto"
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email import encoders
from pathlib import Path

# Rutas de configuración
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
CREDENTIALS_FILE = PROJECT_DIR / "config" / "gmail" / "credentials.json"
TOKEN_FILE = PROJECT_DIR / "config" / "gmail" / "token.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


def output_json(data: dict):
    """Imprime resultado como JSON para que Claude Code lo parsee."""
    print(json.dumps(data, ensure_ascii=False, indent=2))


def check_dependencies():
    """Verifica que las dependencias estén instaladas."""
    missing = []
    try:
        import google.auth  # noqa: F401
    except ImportError:
        missing.append("google-auth")
    try:
        import google_auth_oauthlib  # noqa: F401
    except ImportError:
        missing.append("google-auth-oauthlib")
    try:
        import googleapiclient  # noqa: F401
    except ImportError:
        missing.append("google-api-python-client")

    if missing:
        output_json({
            "status": "error",
            "error": f"Faltan dependencias: {', '.join(missing)}",
            "action_required": f"Ejecutá: pip3 install {' '.join(missing)}"
        })
        sys.exit(1)


def get_gmail_service():
    """Obtiene el servicio de Gmail autenticado."""
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = None

    # Verificar que existe credentials.json
    if not CREDENTIALS_FILE.exists():
        output_json({
            "status": "error",
            "error": "No se encontró credentials.json",
            "action_required": (
                "Seguí la guía en contexto/guia-config-gmail-api.md para "
                "configurar las credenciales OAuth de Gmail."
            )
        })
        sys.exit(1)

    # Cargar token existente
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # Si no hay credenciales válidas, autenticar
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Guardar token para futuras ejecuciones
        TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def create_message(to: str, subject: str, body: str,
                   cc: str = None, bcc: str = None,
                   attachments: list = None) -> dict:
    """Crea el mensaje de email con o sin adjuntos."""

    if attachments:
        message = MIMEMultipart()
        message.attach(MIMEText(body, "plain", "utf-8"))

        for filepath in attachments:
            path = Path(filepath)
            if not path.exists():
                output_json({
                    "status": "error",
                    "error": f"Archivo adjunto no encontrado: {filepath}",
                    "action_required": "Verificá la ruta del archivo."
                })
                sys.exit(1)

            content_type, _ = mimetypes.guess_type(str(path))
            if content_type is None:
                content_type = "application/octet-stream"
            main_type, sub_type = content_type.split("/", 1)

            with open(path, "rb") as f:
                attachment = MIMEBase(main_type, sub_type)
                attachment.set_payload(f.read())

            encoders.encode_base64(attachment)
            attachment.add_header(
                "Content-Disposition", "attachment",
                filename=path.name
            )
            message.attach(attachment)
    else:
        message = MIMEText(body, "plain", "utf-8")

    message["To"] = to
    message["Subject"] = subject
    if cc:
        message["Cc"] = cc
    if bcc:
        message["Bcc"] = bcc

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")
    return {"raw": raw}


def send_email(to: str, subject: str, body: str,
               cc: str = None, bcc: str = None,
               attachments: list = None):
    """Envía el email y retorna el resultado."""
    try:
        service = get_gmail_service()
        message = create_message(to, subject, body, cc, bcc, attachments)
        result = service.users().messages().send(
            userId="me", body=message
        ).execute()

        output_json({
            "status": "sent",
            "message_id": result.get("id", ""),
            "to": to,
            "subject": subject,
            "cc": cc or "",
            "attachments": [Path(a).name for a in (attachments or [])]
        })

    except Exception as e:
        output_json({
            "status": "error",
            "error": str(e),
            "action_required": (
                "Verificá la configuración OAuth. "
                "Si el token expiró, eliminá config/gmail/token.json y "
                "ejecutá de nuevo para reautorizar."
            )
        })
        sys.exit(1)


def auth_only():
    """Solo ejecuta la autorización para generar token.json."""
    try:
        service = get_gmail_service()
        # Verificación simple: si llegamos acá, la auth funcionó
        # No usamos getProfile porque el scope gmail.send no lo permite
        if TOKEN_FILE.exists():
            output_json({
                "status": "authenticated",
                "message": "Autenticación exitosa. Token guardado en config/gmail/token.json"
            })
        else:
            output_json({
                "status": "error",
                "error": "No se generó el token.",
                "action_required": "Revisá la configuración OAuth."
            })
    except Exception as e:
        output_json({
            "status": "error",
            "error": str(e),
            "action_required": "Revisá la configuración OAuth."
        })
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Enviar emails vía Gmail API"
    )
    parser.add_argument("--auth", action="store_true",
                        help="Solo autenticar y guardar token")
    parser.add_argument("--to", help="Destinatario(s), separados por coma")
    parser.add_argument("--subject", help="Asunto del email")
    parser.add_argument("--body", help="Cuerpo del email")
    parser.add_argument("--cc", help="Copia(s), separados por coma")
    parser.add_argument("--bcc", help="Copia(s) oculta(s)")
    parser.add_argument("--attach", action="append", dest="attachments",
                        help="Ruta a archivo adjunto (usar múltiples veces)")

    args = parser.parse_args()

    # Verificar dependencias
    check_dependencies()

    if args.auth:
        auth_only()
        return

    # Validar parámetros obligatorios
    if not args.to or not args.subject or not args.body:
        output_json({
            "status": "error",
            "error": "Faltan parámetros obligatorios: --to, --subject, --body",
            "action_required": "Proveer destinatario, asunto y cuerpo del email."
        })
        sys.exit(1)

    send_email(
        to=args.to,
        subject=args.subject,
        body=args.body,
        cc=args.cc,
        bcc=args.bcc,
        attachments=args.attachments
    )


if __name__ == "__main__":
    main()
