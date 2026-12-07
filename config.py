"""Valores fijos del RPA."""

from pathlib import Path

# Aquí van clientes.xlsx y CACHE_IA
BASE_DIR = Path(__file__).resolve().parent

# Sistemas
URL_ORION = "https://orion.entel.pe/orion/netperfmon/alerts.aspx"
URL_SOIT_LOGIN = "http://192.168.62.112/saf/login/"
URL_SOIT_OIT = "http://192.168.62.112/saf/soit/oit/ver/"  # + OIT + "/"
URL_OUTLOOK = (
    "https://outlook.cloud.microsoft/mail/inbox/id/"
    "AAkALgAAAAAAHYQDEapmEc2byACqAC%2FEWg0A9DohycTzw0iPk68LzsVqFQADQ%2Bb6ygAA?deeplink=mail%2F"
)
URL_WHATSAPP = "https://web.whatsapp.com/"

# Usuarios de Orion: se procesan alarmas sin asignar o asignadas a ellos.
# En la primera vuelta también elvis.ancasi.
USUARIOS_PRIMERA_VUELTA = [
    "Acknowledge",
    "renzo.ramos.olitel",
    "yonal.cordova",
    "dexter.izarra.olitel",
    "juan.chavez.olitel",
    "melanie.cotrina.olitel",
    "elvis.ancasi",
    "anthony.flores.externo",
    "luis.olivares.olitel",
    "paula.arellano.externo",
    "ezio.gonzales.olitel",
    "adilson.olivares.olitel",
    "yoselin.ignacio.olitel",
    "john.pereda.externo",
]
USUARIOS_EQUIPO = [
    "Acknowledge",
    "renzo.ramos.olitel",
    "yonal.cordova",
    "dexter.izarra.olitel",
    "juan.chavez.olitel",
    "melanie.cotrina.olitel",
    "anthony.flores.externo",
    "luis.olivares.olitel",
    "paula.arellano.externo",
    "ezio.gonzales.olitel",
    "adilson.olivares.olitel",
    "yoselin.ignacio.olitel",
    "john.pereda.externo",
]

# WhatsApp
GRUPOS_WHATSAPP_MASIVAS = ["GESTION N2 (TAC & MAT2)", "NOTIFICACION REMEDY HELIX"]
GRUPO_SIN_CLIENTE = "NOTIFICACION REMEDY HELIX"  # alarmas sin cliente identificado

# Correos en copia
CC_INTERNOS = ["mat2@entel.pe", "tac@entel.pe", "empresaspremiumfija@entel.pe", "sactecnico@entel.pe"]
