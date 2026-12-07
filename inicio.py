import config
import estado
from utilidades import reintentar_hasta_lograrlo
import time
from selenium.webdriver.common.by import By


def maximizar_ventana():
    """Maximiza Chrome."""
    wd = estado.wd
    reintentar_hasta_lograrlo(lambda: wd.maximize_window())


def pedir_parametros():
    """Pide el tiempo de espera y si se avisa a clientes con residente."""
    estado.maximo_delay_to_assign = "VALOR INICIAL"
    print("INGRESAR EL TIEMPO LIMITE DE ASIGNACION DE ALARMA (MIN)")
    while type(estado.maximo_delay_to_assign) != float or estado.maximo_delay_to_assign == 0:
        try:
            estado.maximo_delay_to_assign = float(input("INGRESAR EL TIEMPO (MINUTOS) : "))
        except:
            pass
    print("")
    print("")
    print("¿QUIERE MONITOREAR LOS CLIENTES CON RESIDENTES?")
    print("")
    print("INGRESAR '1' COMO RESPUESTA AFIRMATIVA")
    print("INGRESAR '0' EN CASO CONTRARIO")
    print("")
    estado.enviar_casos_residente = "VALOR INICIAL"
    while estado.enviar_casos_residente != 0 and estado.enviar_casos_residente != 1:
        try:
            estado.enviar_casos_residente = int(input("Ingresar '1' o '0' : "))
        except:
            pass
    print("")


def abrir_orion():
    """Abre Orion (el login es manual)."""
    wd = estado.wd
    reintentar_hasta_lograrlo(lambda: wd.get(config.URL_ORION))
    print("========================================")
    print("INGRESAR CREDENCIALES ORION")
    reintentar_hasta_lograrlo(lambda: wd.find_element(By.XPATH, '//*[@id="content"]'))
    while True:
        try:
            wd.find_element(By.XPATH, '//*[@id="alertGrid"]/div[2]/h1')
            estado.user_orion = wd.find_element(By.XPATH, '//*[@id="user-menu-dropdown"]/span[2]').text
            break
        except:
            pass
    print("")
    estado.user_orion = estado.user_orion.lower()


def abrir_soit():
    """Abre SOIT e inicia sesión."""
    wd = estado.wd
    reintentar_hasta_lograrlo(lambda: wd.execute_script(f"window.open('{config.URL_SOIT_LOGIN}')"))
    wd.switch_to.window(wd.window_handles[1])
    while True:
        try:
            wd.find_element(By.XPATH, '//*[@id="id_user"]').send_keys("tlo_asalvador")
            wd.find_element(By.XPATH, '//*[@id="id_passwd"]').send_keys("Soit@saf157@2026")
            time.sleep(2)
            wd.find_element(By.XPATH, '//*[@id="sign-in"]').click()
            time.sleep(4)
            wd.find_element(By.XPATH, '//*[@id="site-name2"]')
            break
        except:
            wd.refresh()
            reintentar_hasta_lograrlo(lambda: wd.find_element(By.XPATH, '//*[@id="id_user"]'))
            pass


def abrir_outlook():
    """Abre Outlook y pone el zoom en 75%."""
    wd = estado.wd
    while True:
        try:
            wd.execute_script(f"window.open('{config.URL_OUTLOOK}')")
            wd.get("chrome://settings/")
            wd.execute_script("chrome.settingsPrivate.setDefaultZoom(0.75);")
            wd.execute_script("document.body.style.zoom='75%'")
            break
        except:
            pass
    wd.execute_script("document.body.style.zoom='75%'")
    wd.switch_to.window(wd.window_handles[2])
    print("LOGARSE EN OUTLOOK")
    reintentar_hasta_lograrlo(lambda: wd.find_element(By.XPATH, '//*[@id="588"]/button[1]/span[2]'))
    time.sleep(1)


def abrir_whatsapp():
    """Abre WhatsApp Web y espera el QR."""
    wd = estado.wd
    reintentar_hasta_lograrlo(lambda: wd.execute_script(f"window.open('{config.URL_WHATSAPP}')"))
    print("Escanear el codigo QR")
    wd.switch_to.window(wd.window_handles[3])
    reintentar_hasta_lograrlo(
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]'),
        lambda: wd.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div/div/div/div[1]').click(),
    )
    wd.switch_to.window(wd.window_handles[0])


def inicializar_memoria():
    """Crea las listas que se mantienen entre vueltas."""
    estado.x = 0
    estado.y = 0
    estado.zz = 0
    estado.list_trigger_time_sent = []
    estado.Lista_alarmas_already_checked = []
    estado.trigger_time_already_checked = []
    estado.Lista_alarmas = []
    estado.trigger_time = []
    estado.Acknowledged_by = []
    estado.Lista_alarmas_2 = []
    estado.trigger_time_2 = []
    estado.Acknowledged_by_2 = []
    estado.list_mail_alarma_sent = []
    estado.list_mail_trigger_time_sent = []
    estado.ntk = 5
    estado.ntk_01 = 0
    estado.ultimo_refresh = time.time()
    estado.var_first_check = 0
    estado.inicio_ejecucion = time.time()
    print("Hora de incio de ejecucion de RPA =", estado.inicio_ejecucion)
    estado.check_to_add = 0
