"""
Escenario de prueba: alarmas que aparecen en Orion a lo largo de ~1 hora simulada.
Cubre: individual, masiva, cliente no identificado, residente, exclusión, alarma que se recupera,
alarma sin OIT, alarma asignada a un ingeniero del equipo, segunda caída del mismo nodo,
ráfaga de 255 alarmas (página 2 de Orion), contactos especiales TGP/UCV/SENCICO y un número
sin WhatsApp.
"""
from datetime import datetime, timedelta

import pandas as pd

INICIO = datetime(2026, 11, 10, 9, 55, 0)        # martes, horario laboral
FMT = "%m/%d/%Y %I:%M %p"


def h(hh, mm, dia=10):
    return datetime(2026, 11, dia, hh, mm)


def txt(d):
    return d.strftime(FMT).lstrip("0").replace("/0", "/").replace(" 0", " ")


class Escenario:
    # (nombre, hora de disparo, asignado, aparece, desaparece)
    ALARMAS = [
        ("SUTRAN - DBA - S403742 - ICA_PESAJE_KM273", h(10, 0), "Acknowledge", h(10, 0), None),
        ("TRANSPORTADORA DE GAS DEL PERU - DBA - S403644 - CAMISEA", h(10, 3), "Acknowledge", h(10, 3), None),
        ("UNIVERSIDAD CESAR VALLEJO - DBA - S427258 - SEDE LIMA NORTE", h(10, 3), "Acknowledge", h(10, 3), None),
        ("SENCICO - DBA - S411450 - TACNA", h(10, 3), "Acknowledge", h(10, 3), None),
        ("ZZQX TELECOM RARA - DBI - S555555", h(10, 5), "Acknowledge", h(10, 5), None),
        ("FALABELLA - DBA - S401111 - TIENDA SAN ISIDRO", h(10, 6), "Acknowledge", h(10, 6), None),
        ("TDA_ENTEL_MIRAFLORES - DBA - S402222", h(10, 6), "Acknowledge", h(10, 6), None),
        ("CLIENTE RECUPERA - DBA - S433333", h(10, 7), "Acknowledge", h(10, 7), h(10, 11)),
        ("NODO SIN CODIGO - DBA - LIMA", h(10, 8), "Acknowledge", h(10, 8), None),
        ("COMPAÑIA HARD DISCOUNT - DBA - S443653 - ROMA", h(10, 9), "juan.chavez.olitel", h(10, 9), None),
        ("OTRO EQUIPO - DBA - S444444", h(10, 9), "persona.de.otra.area", h(10, 9), None),
        ("TUP_E LIMA CENTRO - DBA - S455555", h(10, 10), "Acknowledge", h(10, 10), None),
        ("MINJUS - DBA - S466666 - SEDE CENTRAL", h(10, 12), "usuario.prueba", h(10, 12), None),
        ("SENCICO - DBA - S411422 - CUSCO", h(10, 14), "Acknowledge", h(10, 14), None),
        ("SUTRAN - DBA - S403742 - ICA_PESAJE_KM273", h(10, 40), "Acknowledge", h(10, 40), None),
    ]
    # Ráfaga de 120 alarmas de otra área (se filtran). Con más de 250 el RPA original se cuelga.
    ALARMAS += [(f"RAFAGA {k:03d} - DBA - S7{k:05d}", h(10, 20), "persona.de.otra.area", h(10, 20), h(10, 30))
                for k in range(120)]
    # Historial de fondo (más antiguo), para que la tabla siempre tenga muchas filas.
    FONDO = [(f"HISTORICO {k:03d} - DBA - S9{k:05d}", h(9, 0, 10) - timedelta(minutes=7 * k), "persona.de.otra.area")
             for k in range(600)]

    SOIT = {
        "403742": ("SUPERINTENDENCIA DE TRANSPORTE TERRESTRE - SUTRAN", "CARRETERA PANAMERICANA SUR KM 273\nICA - ICA"),
        "403644": ("TRANSPORTADORA DE GAS DEL PERU S.A.", "CAMISEA KM 0\nCUSCO"),
        "427258": ("UNIVERSIDAD CESAR VALLEJO S.A.C.", "AV. ALFREDO MENDIOLA 6232\nLOS OLIVOS"),
        "411450": ("SERVICIO NACIONAL DE CAPACITACION - SENCICO", "AV. TACNA 123\nTACNA"),
        "555555": ("QWERTY NADA ABC", "AV. SIN NOMBRE 1\nLIMA"),
        "401111": ("SAGA FALABELLA S.A.", "AV. PARDO 100\nSAN ISIDRO"),
        "402222": ("ENTEL PERU S.A.", "AV. LARCO 1\nMIRAFLORES"),
        "433333": ("CLIENTE RECUPERA SAC", "JR. UNO 1\nLIMA"),
        "443653": ("COMPAÑIA HARD DISCOUNT S.A.C.", "AV. TRUJILLO S/N\nLA LIBERTAD"),
        "444444": ("OTRO EQUIPO SAC", "JR. DOS 2\nLIMA"),
        "455555": ("ENTEL PERU S.A.", "AV. LIMA 1\nLIMA"),
        "466666": ("MINISTERIO DE JUSTICIA Y DERECHOS HUMANOS", "AV. SCIPION LLONA 350\nMIRAFLORES"),
        "411422": ("SERVICIO NACIONAL DE CAPACITACION - SENCICO", "AV. CUSCO 1\nCUSCO"),
    }
    SIN_WHATSAPP = {"997543402"}

    def __init__(self):
        self.asignaciones = {}       # alarmas que el RPA se asignó en Orion

    def asignar(self, nombre, hora, usuario):
        self.asignaciones[(nombre, hora)] = usuario

    def filas_orion(self, t):
        ahora = datetime.fromtimestamp(t)
        activas = [(n, d, a) for n, d, a, ap, des in self.ALARMAS if ap <= ahora and (des is None or ahora < des)]
        activas += self.FONDO
        activas.sort(key=lambda r: r[1], reverse=True)          # Orion: más recientes arriba
        return [(n, txt(d), self.asignaciones.get((n, txt(d)), a)) for n, d, a in activas]

    def al_iniciar_ciclo(self, n, t):
        pass


def crear_clientes_xlsx(ruta):
    filas = [
        ("SUTRAN", "Ana Perez", "997 111 222", "ana@sutran.pe"),
        (None, "Luis Rojas", "988-333-444 / fijo 01 4441234", "luis@sutran.pe"),
        ("TRANSPORTADORA DE GAS DEL PERU", "Mesa TGP", "", ""),
        ("UNIVERSIDAD CESAR VALLEJO", "Mesa UCV", "", ""),
        ("SENCICO", "Mesa Sencico", "", ""),
        ("COMPAÑIA HARD DISCOUNT S.A.C.", "Kelly Laca", "955 666 777", "kelly@hd.pe"),
        (None, "Johnny Llanos", "944555666", "johnny@hd.pe"),
        ("SAGA FALABELLA", "Residente", "933 222 111", "res@falabella.pe"),
        ("MINISTERIO DE JUSTICIA Y DERECHOS HUMANOS", "Mesa MINJUS", "966 777 880 / 955 444 333", "redes@minjus.pe"),
    ]
    filas += [(f"EMPRESA DE RELLENO NUMERO {k}", f"Contacto {k}", f"9{k:08d}", f"c{k}@relleno.pe") for k in range(1, 40)]
    pd.DataFrame(filas, columns=["CLIENTE", "CONTACTO", "NÚMERO DE CONTACTO", "CORREO ELECTRÓNICO"]).to_excel(ruta, index=False)
