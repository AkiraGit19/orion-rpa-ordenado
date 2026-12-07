import config
import estado
from utilidades import reintentar_hasta_lograrlo
import time
from clientes.contactos_especiales import cargar_contactos_del_cliente
from orion_dashboard_tracker import registrar_envio
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


def enviar_correos():
    """Envía un correo por cada cliente identificado."""
    for estado.i, estado.element in enumerate(estado.List_empresa_filter_alarm):
        if estado.element != "":
            print("CLIENTE : ", estado.element)
            _abrir_correo_nuevo()
            print("")
            cargar_contactos_del_cliente()
            _escribir_destinatarios_y_copias()
            _escribir_asunto_y_cuerpo()
            _enviar_y_registrar_correo()
            time.sleep(1)


def _abrir_correo_nuevo():
    """Abre un correo nuevo."""
    wd = estado.wd
    wd.switch_to.window(wd.window_handles[2])
    time.sleep(1)
    reintentar_hasta_lograrlo(lambda: wd.find_element(By.XPATH, '//*[@id="588"]/button[1]/span[2]').click())
    time.sleep(1)
    estado.elemento = reintentar_hasta_lograrlo(lambda: wd.switch_to.active_element)


def _escribir_destinatarios_y_copias():
    """Llena Para y CC."""
    wd = estado.wd
    try:
        for estado.correo in estado.list_mail:
            while True:
                try:
                    estado.elemento.send_keys(estado.correo, Keys.TAB)
                    time.sleep(1)
                    estado.elemento.send_keys(Keys.TAB)
                    time.sleep(2)
                    break
                except:
                    pass
    except:
        pass
    time.sleep(1)
    reintentar_hasta_lograrlo(lambda: estado.elemento.send_keys(Keys.TAB))
    time.sleep(2)
    elemento_02 = wd.switch_to.active_element
    for correo_cc in config.CC_INTERNOS:
        elemento_02.click()
        while True:
            try:
                elemento_02.send_keys(correo_cc, Keys.TAB)
                time.sleep(1)
                elemento_02.send_keys(Keys.TAB)
                break
            except:
                pass
        time.sleep(2)
    reintentar_hasta_lograrlo(lambda: elemento_02.send_keys(Keys.TAB))
    time.sleep(1)


def _escribir_asunto_y_cuerpo():
    """Escribe asunto y cuerpo."""
    wd = estado.wd
    estado.elemento_03 = reintentar_hasta_lograrlo(lambda: wd.switch_to.active_element)
    time.sleep(1)
    reintentar_hasta_lograrlo(
        lambda: estado.elemento_03.send_keys(
            "MONITOREO | STATUS: SERVICE DOWN | ", str(estado.Lista_alarmas_2[estado.i]), Keys.ENTER
        )
    )
    time.sleep(1)
    estado.elemento_04 = reintentar_hasta_lograrlo(lambda: wd.switch_to.active_element)
    time.sleep(1)
    estado.Evento_individual = 0
    if estado.Lista_alarmas_2[estado.i] in estado.Lista_alarmas_new:
        estado.mensaje = (
            "Estimados ",
            str(estado.element),
            "\n\nSe observa enlace en DOWN, con la OIT ",
            str(estado.List_oit_filter_alarm[estado.i]),
            " y dirección : " "\n\n",
            str(estado.List_address_filter_alarm[estado.i]),
            "\n\nFavor de confirmar que no tengan corte de energía en la zona, así como también revisar que los equipos estén correctamente conectados y energizados adjuntando fotos.\n\nPara poder seguir atendiendo su incidencia, por favor contactar a nuestra mesa SAC 080077500.\n\nSaludos cordiales/ Best regards",
        )
        estado.Evento_individual = 1
    else:
        estado.mensaje = (
            "Estimados ",
            str(estado.element),
            "\n\nSe observa enlace en DOWN, con la OIT ",
            str(estado.List_oit_filter_alarm[estado.i]),
            " y dirección : " "\n\n",
            str(estado.List_address_filter_alarm[estado.i]),
            "\n\nEs posible que se encuentre dentro de un evento masivo.\n\nLo estaremos manteniendo informado por este medio.\n\nSaludos cordiales/ Best regards",
        )
    time.sleep(1)
    reintentar_hasta_lograrlo(lambda: estado.elemento_04.send_keys(estado.mensaje))
    time.sleep(2)


def _enviar_y_registrar_correo():
    """Envía el correo y lo registra en el dashboard."""
    reintentar_hasta_lograrlo(lambda: estado.list_mail_alarma_sent.append(estado.element))
    reintentar_hasta_lograrlo(
        lambda: estado.list_mail_trigger_time_sent.append(estado.trigger_time_2[estado.i])
    )
    try:
        estado.elemento_04.send_keys(Keys.CONTROL, Keys.ENTER)
    except:
        pass
    if estado.Evento_individual == 1:
        registrar_envio(
            "correo_individual",
            asunto="MONITOREO | STATUS: SERVICE DOWN | " + str(estado.Lista_alarmas_2[estado.i]),
            detalle="Correo enviado",
            referencia=str(estado.element),
        )
    else:
        registrar_envio(
            "correo_masiva",
            asunto="MONITOREO | STATUS: SERVICE DOWN | " + str(estado.Lista_alarmas_2[estado.i]),
            detalle="Correo enviado",
            referencia=str(estado.element),
        )
