import config
import estado
from clientes.ia import buscar_empresa
from clientes.ia import extraer_OITs
from clientes.ia import extraer_empresa
from envios.whatsapp_web import avisar_alarma_sin_cliente
from selenium.webdriver.common.by import By


def consultar_soit_e_identificar_clientes():
    """Busca la OIT en SOIT e identifica al cliente con la IA. Si no lo encuentra, avisa por WhatsApp."""
    wd = estado.wd
    estado.Lista_alarmas_2 = estado.Lista_alarmas_to_send.copy()
    estado.trigger_time_2 = estado.trigger_time_to_send.copy()
    estado.Acknowledged_by_2 = estado.Acknowledged_by_to_send.copy()
    for estado.i, estado.element in enumerate(estado.Lista_alarmas_to_send):
        estado.List_OITs = extraer_OITs(estado.element)
        estado.List_oit_filter_alarm.append(estado.List_OITs)
        wd.switch_to.window(wd.window_handles[1])
        if len(estado.List_OITs) > 0:
            for estado.element_oit in estado.List_OITs:
                while True:
                    try:
                        wd.get(config.URL_SOIT_OIT + str(estado.element_oit) + "/")
                        break
                    except:
                        wd.get(config.URL_SOIT_OIT + str(estado.element_oit[0]) + "/")
                        break
                estado.razon_social = wd.find_element(
                    By.XPATH, '//*[@id="changelist"]/div/fieldset[2]/table/tbody/tr/td[2]'
                ).text
                estado.element_List_address = wd.find_element(
                    By.XPATH, '//*[@id="changelist"]/div/fieldset[2]/table/tbody/tr/td[7]'
                ).text.split("\n")[0]
                estado.List_address.append(estado.element_List_address)
                estado.name_empresa_acotado = extraer_empresa(estado.element)
                estado.empresa, estado.score = buscar_empresa(estado.name_empresa_acotado)
                if estado.score >= 70:
                    estado.List_empresa_filter_alarm.append(estado.empresa)
                    estado.List_address_filter_alarm.append(estado.element_List_address)
                else:
                    wd.switch_to.window(wd.window_handles[1])
                    estado.name_empresa_acotado = extraer_empresa(estado.razon_social)
                    estado.empresa, estado.score = buscar_empresa(estado.name_empresa_acotado)
                    if estado.score >= 70:
                        estado.List_empresa_filter_alarm.append(estado.empresa)
                        estado.List_address_filter_alarm.append(estado.element_List_address)
                    else:
                        estado.List_empresa_filter_alarm.append("")
                        estado.List_address_filter_alarm.append(estado.element_List_address)
                        avisar_alarma_sin_cliente()
                wd.switch_to.window(wd.window_handles[0])
                break
        else:
            estado.List2_i_to_eliminate.append(estado.i)
