import estado
import time
from github_dashboard_sync import sync_dashboard
from selenium.webdriver.common.by import By


def reiniciar_variables_del_ciclo():
    """Reinicia las variables de la vuelta."""
    estado.do_click_01 = 0
    estado.do_click_02 = 0
    estado.do_click_03 = 0
    estado.do_click_04 = 0
    estado.do_click_05 = 0
    estado.do_click_06 = 0
    estado.yy = 1
    estado.zz = 1
    k = 1
    estado.List_i_to_eliminate = []
    estado.List2_i_to_eliminate = []
    estado.Lista_alarmas_new = []
    estado.List_empresa_filter_alarm = []
    estado.List_oit_filter_alarm = []
    estado.List_address_filter_alarm = []
    estado.Lista_alarmas_to_send = []
    estado.trigger_time_to_send = []
    estado.Acknowledged_by_to_send = []
    estado.List_address = []
    estado.List_OITs = []
    estado.trigger_time_new = []
    estado.Acknowledged_by_new = []
    estado.Lista_alarmas_repeated = [[]]
    estado.trigger_time_repeated = [[]]
    estado.Acknowledged_by_repeated = [[]]


def publicar_dashboard():
    """Actualiza el dashboard en GitHub."""
    try:
        estado.ok_dashboard, estado.msg_dashboard = sync_dashboard(force=True)
        print("ORION Dashboard:", estado.msg_dashboard)
    except Exception as exc_dashboard:
        print("ORION Dashboard: publicación inicial no disponible:", exc_dashboard)


def refrescar_paginas_si_corresponde():
    """Recarga Orion y SOIT cada 5 minutos."""
    wd = estado.wd
    if time.time() - estado.ultimo_refresh >= 300:
        try:
            print("Recargando página...")
            print("Hora de refresh =", time.time())
            wd.find_element(By.XPATH, '//*[@id="alertGrid"]/div[2]/h1').click()
            wd.refresh()
            wd.switch_to.window(wd.window_handles[1])
            print()
            time.sleep(4)
            wd.switch_to.window(wd.window_handles[0])
            wd.find_element(By.XPATH, '//*[@id="alertGrid"]/div[2]/h1').click()
            estado.ultimo_refresh = time.time()
        except:
            pass
