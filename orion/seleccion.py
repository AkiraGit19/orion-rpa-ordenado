import estado
from datetime import datetime
from selenium.webdriver.common.by import By


def marcar_alarmas_revisadas():
    """Marca las alarmas de esta vuelta como revisadas."""
    if estado.check_to_add == 1:
        estado.Lista_alarmas_already_checked = (
            estado.Lista_alarmas_already_checked
            + estado.Lista_alarmas[len(estado.Lista_alarmas) - estado.f :]
        )
        print("Lista_alarmas_already_checked = ", estado.Lista_alarmas_already_checked)
        print("")
        estado.trigger_time_already_checked = (
            estado.trigger_time_already_checked + estado.trigger_time[len(estado.trigger_time) - estado.f :]
        )
        print("trigger_time_already_checked = ", estado.trigger_time_already_checked)
        estado.check_to_add = 0
    print("")
    estado.var_first_check = 1
    print("var_first_check = ", estado.var_first_check)


def seleccionar_alarmas_a_enviar():
    """Elige las alarmas a enviar y separa individuales de masivas."""
    estado.vistos = []
    estado.repetidos = []
    estado.check_to_send = 0
    estado.Lista_alarmas_to_send = []
    estado.trigger_time_to_send = []
    estado.Acknowledged_by_to_send = []
    for estado.i, estado.element in enumerate(estado.trigger_time):
        print("Lista_alarmas[i] = ", estado.Lista_alarmas[estado.i])
        print("trigger_time[i] = ", estado.trigger_time[estado.i])
        estado.element_new_format = datetime.strptime(estado.element, "%m/%d/%Y %I:%M %p")
        estado.diftime = datetime.now() - estado.element_new_format
        estado.diftime_horas = estado.diftime.total_seconds() / 60
        if estado.diftime_horas >= estado.maximo_delay_to_assign:
            _verificar_si_sigue_activa()
            _clasificar_individual_o_masiva()


def _verificar_si_sigue_activa():
    """Busca la alarma en Orion; si sigue activa, pasa a envío."""
    wd = estado.wd
    estado.zz = 1
    estado.check_to_send = 0
    while True:
        while True:
            try:
                estado.var_alarm = wd.find_element(
                    By.XPATH,
                    '//*[@id="ext-gen54"]/div['
                    + str(estado.zz)
                    + "]/table/tbody/tr/td[5]/div/div/span[1]/a/span",
                ).text
                print("Rastreo_linea 1458")
                break
            except:
                if estado.zz >= 250:
                    print("Rastreo_linea 1462")
                    break
                pass
        while True:
            try:
                estado.var_triger = wd.find_element(
                    By.XPATH, '//*[@id="ext-gen54"]/div[' + str(estado.zz) + "]/table/tbody/tr/td[7]/div/span"
                ).text
                print("Rastreo_linea 1468")
                break
            except:
                if estado.zz >= 250:
                    print("Rastreo_linea 1473")
                    break
                pass
        if estado.var_alarm == estado.Lista_alarmas[estado.i]:
            print("Rastreo_linea 1478")
            if estado.var_triger == estado.trigger_time[estado.i]:
                print("Rastreo_linea 1480")
                estado.Lista_alarmas_to_send.append(estado.Lista_alarmas[estado.i])
                estado.trigger_time_to_send.append(estado.trigger_time[estado.i])
                estado.Acknowledged_by_to_send.append(estado.Acknowledged_by[estado.i])
                print("Linea 1538")
                estado.check_to_send = 1
                break
            else:
                print("Rastreo_linea 1486")
                estado.zz = estado.zz + 1
                estado.fecha_trigger = datetime.strptime(estado.var_triger, "%m/%d/%Y %I:%M %p").timestamp()
                estado.Form_trigger_time = datetime.strptime(
                    estado.trigger_time[estado.i], "%m/%d/%Y %I:%M %p"
                ).timestamp()
                if estado.fecha_trigger < estado.Form_trigger_time:
                    estado.check_to_send = 0
                    estado.List_i_to_eliminate.append(estado.i)
                    print("List_i_to_eliminate = ", estado.List_i_to_eliminate)
                    print("Linea 1555")
                    break
        else:
            print("Rastreo_linea 1498")
            estado.zz = estado.zz + 1
            estado.fecha_trigger = datetime.strptime(estado.var_triger, "%m/%d/%Y %I:%M %p").timestamp()
            estado.Form_trigger_time = datetime.strptime(
                estado.trigger_time[estado.i], "%m/%d/%Y %I:%M %p"
            ).timestamp()
            if estado.fecha_trigger < estado.Form_trigger_time:
                estado.check_to_send = 0
                estado.List_i_to_eliminate.append(estado.i)
                print("Rastreo_linea 1506")
                print("List_i_to_eliminate = ", estado.List_i_to_eliminate)
                print("Linea 1569")
                break


def _clasificar_individual_o_masiva():
    """Revisa si es masiva (misma hora de disparo que otra)."""
    if estado.check_to_send == 1:
        print("Rastreo_linea 1511")
        if estado.element in estado.vistos:
            estado.repetidos.append(estado.element)
            try:
                if estado.element != estado.repetidos[-2]:
                    estado.Lista_alarmas_repeated.append([])
                    estado.Lista_alarmas_repeated[-1].append(estado.Lista_alarmas[estado.i])
                    estado.trigger_time_repeated.append([])
                    estado.trigger_time_repeated[-1].append(estado.element)
                    estado.Acknowledged_by_repeated.append([])
                    estado.Acknowledged_by_repeated[-1].append(estado.Acknowledged_by[estado.i])
                else:
                    estado.Lista_alarmas_repeated[-1].append(estado.Lista_alarmas[estado.i])
                    estado.trigger_time_repeated[-1].append(estado.element)
                    estado.Acknowledged_by_repeated[-1].append(estado.Acknowledged_by[estado.i])
            except:
                estado.Lista_alarmas_repeated[-1].append(estado.Lista_alarmas[estado.i])
                estado.trigger_time_repeated[-1].append(estado.element)
                estado.Acknowledged_by_repeated[-1].append(estado.Acknowledged_by[estado.i])
        else:
            estado.vistos.append(estado.element)
            estado.Lista_alarmas_new.append(estado.Lista_alarmas[estado.i])
            estado.trigger_time_new.append(estado.element)
            estado.Acknowledged_by_new.append(estado.Acknowledged_by[estado.i])
        estado.List_i_to_eliminate.append(estado.i)
        print("List_i_to_eliminate = ", estado.List_i_to_eliminate)
        print("Linea 1615")


def agrupar_alarmas_masivas():
    """Arma los grupos de masivas."""
    wd = estado.wd
    estado.new_list_trigger_time_repeated = []
    try:
        for estado.element in estado.trigger_time_repeated:
            estado.new_list_trigger_time_repeated.append(estado.element[0])
    except:
        pass
    if not estado.trigger_time_repeated[0]:
        pass
    else:
        for estado.i, estado.element in enumerate(estado.new_list_trigger_time_repeated):
            try:
                estado.indexsearched = estado.trigger_time_new.index(estado.element)
                estado.Lista_alarmas_repeated[estado.i].append(
                    estado.Lista_alarmas_new.pop(estado.indexsearched)
                )
                estado.trigger_time_repeated[estado.i].append(
                    estado.trigger_time_new.pop(estado.indexsearched)
                )
                estado.Acknowledged_by_repeated[estado.i].append(
                    estado.Acknowledged_by_new.pop(estado.indexsearched)
                )
            except:
                pass
        for estado.x in range(len(estado.trigger_time_repeated)):
            estado.ultimo = estado.Lista_alarmas_repeated[estado.x].pop()
            estado.Lista_alarmas_repeated[estado.x].insert(0, estado.ultimo)
            estado.ultimo = estado.trigger_time_repeated[estado.x].pop()
            estado.trigger_time_repeated[estado.x].insert(0, estado.ultimo)
            estado.ultimo = estado.Acknowledged_by_repeated[estado.x].pop()
            estado.Acknowledged_by_repeated[estado.x].insert(0, estado.ultimo)
        wd.refresh()
    print("========================================")
    print("Lista_alarmas_new =", estado.Lista_alarmas_new)
    print("")
    print("trigger_time_new =", estado.trigger_time_new)
    print("")
    print("Acknowledged_by_new =", estado.Acknowledged_by_new)
    print("========================================")
    print("========================================")
    print("Lista_alarmas_repeated=", estado.Lista_alarmas_repeated)
    print("")
    print("trigger_time_repeated=", estado.trigger_time_repeated)
    print("")
    print("Acknowledged_by_repeated=", estado.Acknowledged_by_repeated)
    print("========LO DE ARRIBA ES ANTES DE BUSCAR EN EL SOIT ========")


def quitar_alarmas_procesadas():
    """Quita las alarmas sin OIT y las ya procesadas."""
    for estado.i, estado.element in enumerate(estado.List2_i_to_eliminate):
        print("Rastreo_linea 1806")
        estado.trigger_time_2.pop(estado.element - estado.i)
        estado.Lista_alarmas_2.pop(estado.element - estado.i)
        estado.Acknowledged_by_2.pop(estado.element - estado.i)
        estado.List_oit_filter_alarm.pop(estado.element - estado.i)
    print("")
    print("List_empresa_filter_alarm (para enviar los correos)=", estado.List_empresa_filter_alarm)
    print("")
    print("List_oit_filter_alarm (para enviar los correos)=", estado.List_oit_filter_alarm)
    print("")
    print("List_address_filter_alarm (para enviar los correos)=", estado.List_address_filter_alarm)
    print("========================================")
    print("Lista_alarmas_repeated=", estado.Lista_alarmas_repeated)
    print("")
    print("trigger_time_repeated=", estado.trigger_time_repeated)
    print("")
    print("Acknowledged_by_repeated=", estado.Acknowledged_by_repeated)
    print("========================================")
    print("")
    print("ANTES DE ELIMINAR")
    print("========================================")
    print("Lista_alarmas =", estado.Lista_alarmas)
    print("")
    print("trigger_time =", estado.trigger_time)
    print("")
    print("Acknowledged_by =", estado.Acknowledged_by)
    print("")
    for estado.i, estado.element in enumerate(estado.List_i_to_eliminate):
        print("Rastreo_linea 1793")
        estado.ntk = 0
        estado.trigger_time.pop(estado.element - estado.i)
        estado.Lista_alarmas.pop(estado.element - estado.i)
        estado.Acknowledged_by.pop(estado.element - estado.i)
    print("")
    print("DESPUES DE ELIMINAR")
    print("========================================")
    print("Lista_alarmas =", estado.Lista_alarmas)
    print("")
    print("trigger_time =", estado.trigger_time)
    print("")
    print("Acknowledged_by =", estado.Acknowledged_by)
    print("========================================")
