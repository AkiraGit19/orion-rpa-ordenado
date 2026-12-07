import config
import estado
from utilidades import reintentar_hasta_lograrlo
import time
from clientes.contactos_especiales import cargar_contactos_del_cliente
from orion_dashboard_tracker import registrar_envio
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def avisar_alarma_sin_cliente():
    """Avisa al grupo interno que no se encontró el cliente."""
    wd = estado.wd
    wd.switch_to.window(wd.window_handles[3])
    Find_Orange = estado.element.lower().find("orange")
    if Find_Orange != -1:
        print("score = ", estado.score)
        print("element = ", estado.element)
        print("name_empresa_acotado = ", estado.name_empresa_acotado)
        print("empresa = ", estado.empresa)
    for estado.x in range(1):
        reintentar_hasta_lograrlo(
            lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
            lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
        )
        while True:
            while True:
                try:
                    estado.xpath_busqueda = (
                        "//input[@role='textbox' " "and @aria-label='Buscar un chat o iniciar uno nuevo']"
                    )
                    estado.campo_busqueda = WebDriverWait(wd, 20).until(
                        EC.element_to_be_clickable((By.XPATH, estado.xpath_busqueda))
                    )
                    estado.campo_busqueda.click()
                    estado.campo_busqueda.send_keys(config.GRUPO_SIN_CLIENTE)
                    time.sleep(2)
                    break
                except:
                    pass
            reintentar_hasta_lograrlo(
                lambda: wd.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[2]'),
                lambda: wd.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[2]').click(),
            )
            estado.Grupo_to_send = "any"
            while True:
                try:
                    estado.Grupo_to_send = wd.find_element(
                        By.XPATH,
                        '//*[@id="pane-side"]/div[1]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]/span',
                    ).click()
                    estado.Grupo_to_send = wd.find_element(
                        By.XPATH,
                        '//*[@id="pane-side"]/div[1]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]/span',
                    ).text
                    break
                except:
                    pass
            if estado.Grupo_to_send != config.GRUPO_SIN_CLIENTE:
                wd.refresh()
                reintentar_hasta_lograrlo(
                    lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
                    lambda: wd.find_element(
                        By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'
                    ).click(),
                )
            else:
                break
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys("*AVISO : NO SE ENCONTRO UNA RELACION ENTRE LA ALARMA EN ORION Y LA BASE CLIENTE*")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[2]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys("*Alarma:* ", str(estado.element))
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[4]'
        ).send_keys("*Fecha y hora :* ", str(estado.trigger_time_to_send[estado.i]))
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[4]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[5]'
        ).send_keys("*QUE MAT2 REVISE Y ENVIE CORREO PARA ESTA ALARMA*")
        while True:
            try:
                wd.find_element(
                    By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div/div/div[3]/div/button'
                ).click()
                break
            except:
                print("Error al querer retroceder dentro de whatsapp")
                pass
        time.sleep(1)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ENTER)
        time.sleep(4)


def enviar_masivas_por_whatsapp():
    """Envía las masivas a los grupos internos."""
    wd = estado.wd
    try:
        if not estado.trigger_time_repeated[0]:
            pass
        else:
            wd.switch_to.window(wd.window_handles[3])
            estado.ListaGrupos = config.GRUPOS_WHATSAPP_MASIVAS
            estado.String_lista_alarms = ""
            for estado.f, estado.element in enumerate(estado.ListaGrupos):
                _abrir_grupo()
                _escribir_lista_de_masivas()
                _enviar_mensaje_de_masivas()
            registrar_envio(
                "masiva",
                asunto=estado.String_lista_alarms,
                detalle="Evento masivo enviado por WhatsApp",
                referencia="masivo",
            )
    except:
        pass


def _abrir_grupo():
    """Busca y abre el grupo."""
    wd = estado.wd
    reintentar_hasta_lograrlo(
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
    )
    while True:
        while True:
            try:
                estado.xpath_busqueda = (
                    "//input[@role='textbox' " "and @aria-label='Buscar un chat o iniciar uno nuevo']"
                )
                estado.campo_busqueda = WebDriverWait(wd, 20).until(
                    EC.element_to_be_clickable((By.XPATH, estado.xpath_busqueda))
                )
                estado.campo_busqueda.click()
                estado.campo_busqueda.send_keys(estado.element)
                time.sleep(2)
                break
            except:
                pass
        reintentar_hasta_lograrlo(
            lambda: wd.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[2]'),
            lambda: wd.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[2]').click(),
        )
        estado.Grupo_to_send = "any"
        while True:
            try:
                estado.Grupo_to_send = wd.find_element(
                    By.XPATH,
                    '//*[@id="pane-side"]/div[1]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]/span',
                ).click()
                estado.Grupo_to_send = wd.find_element(
                    By.XPATH,
                    '//*[@id="pane-side"]/div[1]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]/span',
                ).text
                break
            except:
                pass
        if estado.Grupo_to_send != estado.element:
            wd.refresh()
            reintentar_hasta_lograrlo(
                lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
                lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
            )
        else:
            break


def _escribir_lista_de_masivas():
    """Escribe el mensaje de masivas."""
    wd = estado.wd
    if len(estado.list_trigger_time_sent) == 0:
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys("*MONITOREO DE SOLARWINS*")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[2]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys("*#### LISTA DE ALARMAS MASIVAS ####*")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[4]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        estado.varhelp = 5
        for estado.x in range(len(estado.Lista_alarmas_repeated)):
            for estado.y in range(len(estado.Lista_alarmas_repeated[estado.x])):
                wd.find_element(
                    By.XPATH,
                    '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                    + str(5 + estado.y)
                    + "]",
                ).send_keys(str(estado.Lista_alarmas_repeated[estado.x][estado.y]))
                wd.find_element(
                    By.XPATH,
                    '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                    + str(5 + estado.y)
                    + "]",
                ).send_keys(Keys.ALT, Keys.ENTER)
                if estado.f == 0:
                    estado.String_lista_alarms = (
                        estado.String_lista_alarms
                        + str(estado.Lista_alarmas_repeated[estado.x][estado.y])
                        + "\n"
                    )
            estado.list_trigger_time_sent.append(estado.trigger_time_repeated[estado.x][0])
            estado.varhelp = estado.varhelp + len(estado.Lista_alarmas_repeated[estado.x])
            wd.find_element(
                By.XPATH,
                '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                + str(estado.varhelp)
                + "]",
            ).send_keys("*Fecha y hora :* ", str(estado.trigger_time_repeated[estado.x][0]))
            wd.find_element(
                By.XPATH,
                '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                + str(estado.varhelp)
                + "]",
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH,
                '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                + str(estado.varhelp + 1)
                + "]",
            ).send_keys(Keys.ALT, Keys.ENTER)
    else:
        for estado.i, estado.element in enumerate(estado.new_list_trigger_time_repeated):
            if estado.element not in estado.list_trigger_time_sent:
                estado.id_to_next = estado.i
                break
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys("*MONITOREO DE SOLARWINS*")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[2]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys("*#### LISTA DE ALARMAS MASIVAS ####*")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[4]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        estado.varhelp = 5
        try:
            for estado.x in range(len(estado.Lista_alarmas_repeated) - estado.id_to_next):
                for estado.y in range(len(estado.Lista_alarmas_repeated[estado.x + estado.id_to_next])):
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                        + str(5 + estado.y)
                        + "]",
                    ).send_keys(
                        "*", str(estado.Lista_alarmas_repeated[estado.x + estado.id_to_next][estado.y]), "*"
                    )
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                        + str(5 + estado.y)
                        + "]",
                    ).send_keys(Keys.ALT, Keys.ENTER)
                    if estado.f == 0:
                        estado.String_lista_alarms = (
                            estado.String_lista_alarms
                            + str(estado.Lista_alarmas_repeated[estado.x][estado.y])
                            + "\n"
                        )
                estado.list_trigger_time_sent.append(
                    estado.trigger_time_repeated[estado.x + estado.id_to_next][0]
                )
                estado.varhelp = estado.varhelp + len(
                    estado.Lista_alarmas_repeated[estado.x + estado.id_to_next]
                )
                wd.find_element(
                    By.XPATH,
                    '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                    + str(estado.varhelp)
                    + "]",
                ).send_keys(
                    "*Fecha y hora :* ", str(estado.trigger_time_repeated[estado.x + estado.id_to_next][0])
                )
                wd.find_element(
                    By.XPATH,
                    '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                    + str(estado.varhelp)
                    + "]",
                ).send_keys(Keys.ALT, Keys.ENTER)
                wd.find_element(
                    By.XPATH,
                    '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p['
                    + str(estado.varhelp + 1)
                    + "]",
                ).send_keys(Keys.ALT, Keys.ENTER)
        except:
            pass


def _enviar_mensaje_de_masivas():
    """Envía el mensaje."""
    wd = estado.wd
    while True:
        try:
            wd.find_element(
                By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div/div/div[3]/div/button'
            ).click()
            break
        except:
            print("Error al querer retroceder dentro de whatsapp")
            pass
    time.sleep(1)
    wd.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p').send_keys(
        Keys.ENTER
    )
    estado.list_trigger_time_sent = []
    time.sleep(4)
    print("LONGITUD DE Lista_alarmas = ", len(estado.Lista_alarmas))


def enviar_whatsapp_a_clientes():
    """Envía WhatsApp a los contactos de cada cliente."""
    wd = estado.wd
    try:
        if not estado.List_empresa_filter_alarm[0]:
            wd.switch_to.window(wd.window_handles[0])
        else:
            wd.switch_to.window(wd.window_handles[3])
            wd.refresh()
            reintentar_hasta_lograrlo(
                lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
                lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
            )
            print("")
            for estado.i, estado.element in enumerate(estado.List_empresa_filter_alarm):
                if estado.element != "":
                    cargar_contactos_del_cliente()
                    print("contactos_telefonos: ", estado.dic_contactos_telefonos)
                    for estado.telefono in estado.dic_contactos_telefonos:
                        _abrir_chat_del_numero()
                        _escribir_y_enviar_mensaje_al_cliente()
                    wd.refresh()
            wd.switch_to.window(wd.window_handles[0])
    except:
        wd.switch_to.window(wd.window_handles[0])
        pass


def _abrir_chat_del_numero():
    """Abre el chat del número o detecta que no tiene WhatsApp."""
    wd = estado.wd
    reintentar_hasta_lograrlo(
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
    )
    header_whastapp = "any_value"
    var_contacto_no_tiene_whatsapp = 0
    while True:
        print("RASTRO LINEA 2799")
        try:
            wd.find_element(
                By.XPATH,
                '//*[@id="app"]/div/div/div[3]/div/div[3]/header/header/div/span/div/span/div/span/div/button',
            ).click()
            print("RASTRO LINEA 2809")
            estado.buscador = WebDriverWait(wd, 7).until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        "//input[@role='textbox' and @aria-label='Buscar nombre, núm. o @nombre de usuario']",
                    )
                )
            )
            estado.buscador.click()
            estado.buscador.send_keys(estado.telefono)
            time.sleep(4)
            estado.var_check = 5
            while estado.var_check == 5:
                estado.var_check = 0
                try:
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div/div/span',
                    )
                    estado.telefono = wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div/div/span',
                    ).text
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div/div/span',
                    ).click()
                    break
                except:
                    estado.var_check = estado.var_check + 1
                    pass
                try:
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[1]/div/span',
                    )
                    estado.telefono = wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[1]/div/span',
                    ).text
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[1]/div/span',
                    ).click()
                    break
                except:
                    estado.var_check = estado.var_check + 1
                    pass
                try:
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[2]/div/span',
                    )
                    estado.telefono = wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[2]/div/span',
                    ).text
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div[2]/div[2]/div[2]/div/span',
                    ).click()
                    break
                except:
                    estado.var_check = estado.var_check + 1
                    pass
                try:
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div/div/div/div/div/div[2]/div[1]/div/div/span/div/div/span',
                    )
                    estado.telefono = wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div/div/div/div/div/div[2]/div[1]/div/div/span/div/div/span',
                    ).text
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div/div/div/div/div/div[2]/div[1]/div/div/span/div/div/span',
                    ).click()
                    break
                except:
                    estado.var_check = estado.var_check + 1
                    pass
                try:
                    wd.find_element(
                        By.XPATH,
                        '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]/div/div/div/h2/span',
                    )
                    var_contacto_no_tiene_whatsapp = 1
                    wd.refresh()
                    break
                except:
                    estado.var_check = estado.var_check + 1
                    pass
                time.sleep(2)
            header_whastapp = "any"
            print("telefono = ", estado.telefono)
            while var_contacto_no_tiene_whatsapp != 1 and header_whastapp != estado.telefono:
                try:
                    wd.find_element(
                        By.XPATH, '//*[@id="main"]/header/div[1]/div[2]/div/div/div/div/div/span'
                    ).text
                    header_whastapp = wd.find_element(
                        By.XPATH, '//*[@id="main"]/header/div[1]/div[2]/div/div/div/div/div/span'
                    ).text
                except:
                    pass
            break
        except:
            pass
    while var_contacto_no_tiene_whatsapp != 1:
        try:
            wd.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p')
            break
        except:
            pass


def _escribir_y_enviar_mensaje_al_cliente():
    """Escribe y envía el aviso al cliente, y lo registra en el dashboard."""
    wd = estado.wd
    try:
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys("NOTIFICACION DE CAIDA DE SERVICIO")
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[2]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys("Estimado ", str(estado.element))
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[3]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[4]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[5]'
        ).send_keys(
            "Se observa enlace en DOWN, con la OIT ",
            str(estado.List_oit_filter_alarm[estado.i]),
            " y dirección : ",
            str(estado.List_address_filter_alarm[estado.i]),
        )
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[5]'
        ).send_keys(Keys.ALT, Keys.ENTER)
        if estado.Lista_alarmas_2[estado.i] in estado.Lista_alarmas_new:
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[6]'
            ).send_keys(
                "Favor de confirmar que no tengan corte de energía en la zona, así como también revisar que los equipos estén correctamente conectados y energizados adjuntando fotos."
            )
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[6]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[7]'
            ).send_keys(
                "Para poder seguir atendiendo su incidencia, por favor contactar a nuestra mesa SAC 080077500."
            )
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[7]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[8]'
            ).send_keys("Correo :sactecnico@entel.pe")
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[8]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[9]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[10]'
            ).send_keys("Quedamos atentos a sus comentarios")
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[10]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[11]'
            ).send_keys("Saludos cordiales")
        else:
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[6]'
            ).send_keys("Es posible que se encuentre dentro de un evento masivo")
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[6]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[7]'
            ).send_keys("Lo estaremos manteniendo informado por este medio")
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[7]'
            ).send_keys(Keys.ALT, Keys.ENTER)
            wd.find_element(
                By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div/p[8]'
            ).send_keys("Saludos cordiales")
        time.sleep(1)
        wd.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]/p'
        ).send_keys(Keys.ENTER)
        registrar_envio(
            "whatsapp",
            asunto=estado.telefono,
            detalle="Mensaje WhatsApp enviado",
            referencia=str(estado.element),
        )
        time.sleep(3)
    except:
        wd.refresh()
        pass
