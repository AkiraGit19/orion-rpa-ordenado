"""RPA Orion. Se ejecuta con: python main.py"""

from selenium import webdriver

import estado
from ciclo.preparacion import (
    publicar_dashboard,
    refrescar_paginas_si_corresponde,
    reiniciar_variables_del_ciclo,
)
from clientes.ia import inicializar_ia
from envios.correo_outlook import enviar_correos
from envios.whatsapp_web import enviar_masivas_por_whatsapp, enviar_whatsapp_a_clientes
from inicio import (
    abrir_orion,
    abrir_outlook,
    abrir_soit,
    abrir_whatsapp,
    inicializar_memoria,
    maximizar_ventana,
    pedir_parametros,
)
from orion.lectura import contar_alarmas_nuevas, leer_alarmas_de_orion
from orion.seleccion import (
    agrupar_alarmas_masivas,
    marcar_alarmas_revisadas,
    quitar_alarmas_procesadas,
    seleccionar_alarmas_a_enviar,
)
from soit.consulta import consultar_soit_e_identificar_clientes
from ventana_control import esperar_si_pausado, iniciar_ventana_control


def arrancar():
    """Abre Chrome, carga la IA e inicia las sesiones."""
    estado.wd = webdriver.Chrome()
    iniciar_ventana_control()
    inicializar_ia()
    maximizar_ventana()
    pedir_parametros()
    abrir_orion()
    abrir_soit()
    abrir_outlook()
    abrir_whatsapp()
    inicializar_memoria()


def ejecutar_ciclo():
    """Una vuelta del monitoreo."""
    esperar_si_pausado()
    reiniciar_variables_del_ciclo()
    publicar_dashboard()
    refrescar_paginas_si_corresponde()
    # Orion
    contar_alarmas_nuevas()
    leer_alarmas_de_orion()
    marcar_alarmas_revisadas()
    # Selección
    seleccionar_alarmas_a_enviar()
    agrupar_alarmas_masivas()
    # Clientes
    consultar_soit_e_identificar_clientes()
    quitar_alarmas_procesadas()
    # Envíos
    enviar_correos()
    enviar_masivas_por_whatsapp()
    enviar_whatsapp_a_clientes()


def main():
    arrancar()
    while True:
        ejecutar_ciclo()


if __name__ == "__main__":
    main()
