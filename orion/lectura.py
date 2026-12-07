import config
import estado
from utilidades import reintentar_hasta_lograrlo
from datetime import datetime
from datetime import time as dt_time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def contar_alarmas_nuevas():
    """Cuenta las alarmas nuevas arriba de la tabla (queda en estado.ntk_01)."""
    wd = estado.wd
    if len(estado.Lista_alarmas_already_checked) > 0:
        print("Lista_alarmas_already_checked =", estado.Lista_alarmas_already_checked)
        while True:
            while True:
                try:
                    estado.List_element = wd.find_element(
                        By.XPATH,
                        '//*[@id="ext-gen54"]/div['
                        + str(estado.zz)
                        + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
                    ).text
                    break
                except:
                    if estado.zz >= 250:
                        break
                    pass
            while True:
                try:
                    estado.trigger_element = wd.find_element(
                        By.XPATH,
                        '//*[@id="ext-gen54"]/div[' + str(estado.zz) + "]/table/tbody/tr/td[7]/div/span",
                    ).text
                    break
                except:
                    if estado.zz >= 250:
                        break
                    pass
            while True:
                try:
                    estado.Acknowledged_element = wd.find_element(
                        By.XPATH,
                        '//*[@id="ext-gen54"]/div[' + str(estado.zz) + "]/table/tbody/tr/td[8]/div/span",
                    ).text
                    break
                except:
                    if estado.zz >= 250:
                        break
                    pass
            if estado.List_element in estado.Lista_alarmas_already_checked:
                if estado.trigger_element in estado.trigger_time_already_checked:
                    estado.ntk_01 = estado.zz - 1
                    break
                else:
                    estado.zz = estado.zz + 1
                    estado.fecha_trigger = datetime.strptime(
                        estado.trigger_element, "%m/%d/%Y %I:%M %p"
                    ).timestamp()
                    estado.First_trigger_time_already_checked = datetime.strptime(
                        estado.trigger_time_already_checked[0], "%m/%d/%Y %I:%M %p"
                    ).timestamp()
                    if estado.fecha_trigger < estado.First_trigger_time_already_checked:
                        estado.ntk_01 = estado.zz - 1
                        break
            else:
                estado.zz = estado.zz + 1
                estado.fecha_trigger = datetime.strptime(
                    estado.trigger_element, "%m/%d/%Y %I:%M %p"
                ).timestamp()
                estado.First_trigger_time_already_checked = datetime.strptime(
                    estado.trigger_time_already_checked[0], "%m/%d/%Y %I:%M %p"
                ).timestamp()
                if estado.fecha_trigger < estado.First_trigger_time_already_checked:
                    estado.ntk_01 = estado.zz - 1
                    break


def leer_alarmas_de_orion():
    """Lee la tabla de Orion y guarda las alarmas nuevas."""
    wd = estado.wd
    estado.f = 0
    for estado.x in range(estado.ntk + estado.ntk_01 + len(estado.Lista_alarmas)):
        while True:
            try:
                if estado.x < 250:
                    _leer_fila_pagina_1()
                elif estado.x < 500:
                    _leer_fila_pagina_2()
                elif estado.x < 750:
                    _leer_fila_pagina_3()
                elif estado.x < 1000:
                    _leer_fila_pagina_4()
                print("Rastreo_33")
                break
            except:
                if (
                    wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                        "value"
                    )
                    == "4"
                ):
                    break
                print("Rastreo_34")
                pass
        _filtrar_y_guardar_alarma()
        _pasar_a_la_siguiente_fila()


def _leer_fila_pagina_1():
    """Lee una fila de la página 1."""
    wd = estado.wd
    print(
        "((wd.get_attribute('value'))) = ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Valor de YY = ", estado.yy)
    estado.var_Acknowledged_by = wd.find_element(
        By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[8]/div/span"
    ).text
    estado.var_Lista_alarmas = wd.find_element(
        By.XPATH,
        '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
    ).text
    estado.var_trigger_time = wd.find_element(
        By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[7]/div/span"
    ).text


def _leer_fila_pagina_2():
    """Lee una fila de la página 2."""
    wd = estado.wd
    print("Rastreo_01")
    print(
        "((wd.get_attribute('value'))) = ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
    while True:
        try:
            print("Rastreo_02")
            print(
                "((wd.get_attribute('value'))) = ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_00002")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "1"
                and estado.do_click_01 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                print("Rastreo_03")
                estado.do_click_01 = 1
            break
        except:
            print("Rastreo_04")
            pass
    while True:
        try:
            print("Rastreo_05")
            wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]')
            print("Rastreo_06")
            break
        except:
            print("Rastreo_07")
            pass
    print("Rastreo_08")
    print(
        "wd.get_attribute('value') ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
    print("")
    if (
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value")
        == "2"
    ):
        print("Rastreo_09")
        print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
        estado.do_click_01 = 0
        estado.var_Acknowledged_by = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[8]/div/span"
        ).text
        estado.var_Lista_alarmas = wd.find_element(
            By.XPATH,
            '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
        ).text
        estado.var_trigger_time = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[7]/div/span"
        ).text
        print("Rastreo_10")


def _leer_fila_pagina_3():
    """Lee una fila de la página 3."""
    wd = estado.wd
    print("Rastreo_11")
    print(
        "((wd.get_attribute('value'))) = ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
    while True:
        try:
            print("Rastreo_12")
            print(
                "((wd.get_attribute('value'))) = ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_11112")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "1"
                and estado.do_click_02 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                estado.do_click_02 = 1
                print("Rastreo_13")
            break
        except:
            pass
    while True:
        try:
            print("Rastreo_14")
            print(
                "((wd.get_attribute('value'))) = ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_11114")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "2"
                and estado.do_click_03 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                estado.do_click_03 = 1
                print("Rastreo_15")
            break
        except:
            pass
    while True:
        try:
            print("Rastreo_16")
            wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]')
            print("Rastreo_17")
            break
        except:
            pass
    print("Rastreo_18")
    print(
        "wd.get_attribute('value') ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Rastreo_11118")
    if (
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value")
        == "3"
    ):
        estado.do_click_02 = 0
        estado.do_click_03 = 0
        print("Rastreo_19")
        print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
        estado.var_Acknowledged_by = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[8]/div/span"
        ).text
        estado.var_Lista_alarmas = wd.find_element(
            By.XPATH,
            '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
        ).text
        estado.var_trigger_time = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[7]/div/span"
        ).text
        print("Rastreo_20")


def _leer_fila_pagina_4():
    """Lee una fila de la página 4."""
    wd = estado.wd
    print("Rastreo_21")
    print(
        "((wd.get_attribute('value'))) = ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
    while True:
        try:
            print("Rastreo_22")
            print(
                "wd.get_attribute('value') ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_22222")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "1"
                and estado.do_click_04 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                estado.do_click_04 = 1
                print("Rastreo_23")
            break
        except:
            pass
    while True:
        try:
            print("Rastreo_24")
            print(
                "wd.get_attribute('value') ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_22224")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "2"
                and estado.do_click_05 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                estado.do_click_05 = 1
                print("Rastreo_25")
            break
        except:
            pass
    while True:
        try:
            print("Rastreo_26")
            print(
                "wd.get_attribute('value') ",
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                ),
            )
            print("Rastreo_222226")
            if (
                wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
                    "value"
                )
                == "3"
                and estado.do_click_06 == 0
            ):
                WebDriverWait(wd, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
                ).click()
                estado.do_click_06 = 1
                print("Rastreo_27")
            break
        except:
            pass
    while True:
        try:
            print("Rastreo_28")
            wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]')
            print("Rastreo_29")
            break
        except:
            pass
    print("Rastreo_30")
    print(
        "wd.get_attribute('value') ",
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value"),
    )
    print("Rastreo_333330")
    if (
        wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute("value")
        == "4"
    ):
        estado.do_click_04 = 0
        estado.do_click_05 = 0
        estado.do_click_06 = 0
        print("Rastreo_31")
        print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
        estado.var_Acknowledged_by = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[8]/div/span"
        ).text
        estado.var_Lista_alarmas = wd.find_element(
            By.XPATH,
            '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
        ).text
        estado.var_trigger_time = wd.find_element(
            By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.yy) + "]/table/tbody/tr/td[7]/div/span"
        ).text
        print("Rastreo_32")


def _filtrar_y_guardar_alarma():
    """Aplica los filtros y guarda la alarma si es nueva."""
    if estado.var_first_check == 0:
        estado.list_user_Acknowledged = config.USUARIOS_PRIMERA_VUELTA
    else:
        estado.list_user_Acknowledged = config.USUARIOS_EQUIPO
    if estado.var_Acknowledged_by in estado.list_user_Acknowledged:
        estado.find_resident_1 = estado.var_Lista_alarmas.lower().find("falabella")
        estado.find_resident_2 = estado.var_Lista_alarmas.lower().find("sencico")
        estado.find_resident_3 = estado.var_Lista_alarmas.lower().find("compartamos")
        estado.find_resident_4 = estado.var_Lista_alarmas.lower().find("alfin banco")
        estado.find_resident_5 = estado.var_Lista_alarmas.lower().find("sernanp")
        estado.find_resident_6 = estado.var_Lista_alarmas.lower().find("tinka")
        estado.find_tienda = estado.var_Lista_alarmas.find("TDA_ENTEL")
        estado.find_VP = estado.var_Lista_alarmas.lower().find("entel vp")
        estado.find_defensa_banda = estado.var_Lista_alarmas.lower().find("defensa banda")
        estado.var_time = datetime.strptime(estado.var_trigger_time, "%m/%d/%Y %I:%M %p")
        estado.dia = estado.var_time.weekday()
        estado.hora = estado.var_time.time()
        estado.horario_general = estado.dia >= 5 or (
            estado.dia <= 4 and (estado.hora < dt_time(8, 30) or estado.hora >= dt_time(18, 0))
        )
        estado.horario_tinka = (
            estado.dia == 6
            or (estado.dia <= 4 and (estado.hora < dt_time(8, 30) or estado.hora >= dt_time(18, 0)))
            or (estado.dia == 5 and (estado.hora < dt_time(8, 30) or estado.hora >= dt_time(12, 30)))
        )
        estado.cliente_residente = (
            estado.find_resident_1 != -1
            or estado.find_resident_2 != -1
            or estado.find_resident_3 != -1
            or estado.find_resident_4 != -1
            or estado.find_resident_5 != -1
        )
        estado.es_tinka = estado.find_resident_6 != -1
        estado.fecha_timestamp = datetime.strptime(estado.var_trigger_time, "%m/%d/%Y %I:%M %p").timestamp()
        if estado.enviar_casos_residente == 1 or (
            estado.enviar_casos_residente == 0
            and (
                (not estado.cliente_residente and not estado.es_tinka)
                or (estado.cliente_residente and estado.horario_general)
                or (estado.es_tinka and estado.horario_tinka)
            )
        ):
            if estado.find_tienda == -1 and estado.find_VP == -1 and estado.find_defensa_banda == -1:
                print("PASA")
                print("Rastreo_previo a IF (LINE-1289)")
                if estado.var_Lista_alarmas not in estado.Lista_alarmas_already_checked:
                    if estado.var_trigger_time not in estado.trigger_time_already_checked:
                        print("Rastreo LINE-1293")
                        estado.w1 = ""
                        estado.w2 = ""
                        estado.w3 = ""
                        while estado.w1 == "" or estado.w2 == "" or estado.w3 == "":
                            reintentar_hasta_lograrlo(
                                lambda: estado.Lista_alarmas.append(estado.var_Lista_alarmas),
                                lambda: print("Rastreo_37"),
                            )
                            reintentar_hasta_lograrlo(
                                lambda: estado.trigger_time.append(estado.var_trigger_time),
                                lambda: print("Rastreo_38"),
                            )
                            reintentar_hasta_lograrlo(
                                lambda: estado.Acknowledged_by.append(estado.var_Acknowledged_by),
                                lambda: print("Rastreo_36"),
                            )
                            estado.check_to_add = 1
                            estado.f = estado.f + 1
                            estado.w1 = estado.Lista_alarmas[-1]
                            estado.w2 = estado.trigger_time[-1]
                            estado.w3 = estado.Acknowledged_by[-1]
                            print("Rastreo_39 , LINEA 1400")
                            print("========================================")
                            print("Lista_alarmas=", estado.Lista_alarmas)
                            print("")
                            print("trigger_time=", estado.trigger_time)
                            print("")
                            print("Acknowledged_by=", estado.Acknowledged_by)
                            print("========================================")
                            print("Rastreo_LINEA 1408")


def _pasar_a_la_siguiente_fila():
    """Pasa a la siguiente fila (o a la siguiente página después de la 250)."""
    wd = estado.wd
    estado.yy = estado.yy + 1
    if estado.yy >= 251:
        estado.yy = 1
        estado.var_get_attribute = wd.find_element(
            By.XPATH, '//input[contains(@class,"x-tbar-page-number")]'
        ).get_attribute("value")
        estado.Integer_varget_attribute = int(estado.var_get_attribute)
        WebDriverWait(wd, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[contains(@class, "x-tbar-page-next")]'))
        ).click()
        print("Rastreo_03030303")
        while wd.find_element(By.XPATH, '//input[contains(@class,"x-tbar-page-number")]').get_attribute(
            "value"
        ) != str(estado.Integer_varget_attribute + 1):
            try:
                print("Rastreo_00003")
                estado.yy = 1
                print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
                print("Rastreo_000000003")
            except:
                pass
        print("Valor de YYYYYYYYYYYYYYYYY = ", estado.yy)
