import estado
from clientes.ia import obtener_contactos


def cargar_contactos_del_cliente():
    """Correos y teléfonos del cliente. TGP, UCV y Sencico van por OIT; el resto sale de clientes.xlsx."""
    client_1 = estado.element.lower().find("transportadora de gas del peru")
    client_2 = estado.element.lower().find("tgp")
    find_starlink = estado.element.lower().find("starlink")
    client_3 = estado.element.lower().find("ucv")
    client_4 = estado.element.lower().find("universidad cesar vallejo")
    client_5 = estado.element.lower().find("sencico")
    estado.list_mail = []
    estado.dic_contactos_telefonos = []
    if client_1 != -1 or client_2 != -1:
        if find_starlink != -1:
            if estado.List_oit_filter_alarm[estado.i][0] in [
                "403644",
                "403645",
                "403650",
                "403654",
                "403655",
                "403657",
            ]:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                    "aruiza@tgp.com.pe",
                    "atencionalcliente@axessnet.com",
                    "cesar.castro@hispasat.com",
                    "cristian.solarte@hispasat.com",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402", "965714652"]
            elif estado.List_oit_filter_alarm[estado.i][0] in [
                "403646",
                "403648",
                "403649",
                "403651",
                "403656",
            ]:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                    "lsalazar@tgp.com.pe",
                    "atencionalcliente@axessnet.com",
                    "cesar.castro@hispasat.com",
                    "cristian.solarte@hispasat.com",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402", "989029083"]
            else:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                    "atencionalcliente@axessnet.com",
                    "cesar.castro@hispasat.com",
                    "cristian.solarte@hispasat.com",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402"]
        else:
            if estado.List_oit_filter_alarm[estado.i][0] in [
                "403644",
                "403645",
                "403650",
                "403654",
                "403655",
                "403657",
            ]:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                    "aruiza@tgp.com.pe",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402", "965714652"]
            elif estado.List_oit_filter_alarm[estado.i][0] in [
                "403646",
                "403648",
                "403649",
                "403651",
                "403656",
            ]:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                    "lsalazar@tgp.com.pe",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402", "989029083"]
            else:
                estado.list_mail = [
                    "dlira@tgp.com.pe",
                    "npaz@tgp.com.pe",
                    "jtarazona@tgp.com.pe",
                    "NOC@tgp.com.pe",
                ]
                estado.dic_contactos_telefonos = ["997543256", "997543402"]
    elif client_3 != -1 or client_4 != -1:
        if estado.List_oit_filter_alarm[estado.i][0] in ["427258"]:
            estado.list_mail = ["ecajahuanca@ucv.edu.pe", "jyesquen@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649", "971404022"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427250"]:
            estado.list_mail = ["jhuamanc@ucv.edu.pe", "jyesquen@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["975171829", "971404022"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427246"]:
            estado.list_mail = ["cquintana@ucv.edu.pe", "jyesquen@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["979996664", "971404022"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427244"]:
            estado.list_mail = ["wreque@ucv.edu.pe", "jblas@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["943628772", "943481026"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427256"]:
            estado.list_mail = ["ecajahuanca@ucv.edu.pe", "eaudante@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649", "967795214"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["471047"]:
            estado.list_mail = ["ecajahuanca@ucv.edu.pe", "nvarillas@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649", "987557869"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427252"]:
            estado.list_mail = ["ecajahuanca@ucv.edu.pe", "jyesquen@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649", "961400865"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427249"]:
            estado.list_mail = ["llopezc@ucv.edu.pe", "jpastor@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["969521491", "969170135"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427240"]:
            estado.list_mail = ["jhuamanc@ucv.edu.pe", "malvan@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["975171829", "925045731"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427242"]:
            estado.list_mail = ["jhuamanc@ucv.edu.pe", "malvan@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["975171829", "925045731"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427238"]:
            estado.list_mail = ["jhuamanc@ucv.edu.pe", "jvergaray@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["975171829", "996599185"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["374238"]:
            estado.list_mail = ["cleonm@ucv.edu.pe", "jvergaray@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["944233776", "996599185"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["427260"]:
            estado.list_mail = ["jleyva@ucv.edu.pe", "jvergaray@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["955307099", "996599185"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["440193"]:
            estado.list_mail = ["jleyva@ucv.edu.pe", "jvergaray@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["955307099", "996599185"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["486044"]:
            estado.list_mail = ["emolocho@ucv.edu.pe", "ecajahuanca@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649"]
        elif estado.List_oit_filter_alarm[estado.i][0] in ["469903", "472505", "483345"]:
            estado.list_mail = ["ecajahuanca@ucv.edu.pe"]
            estado.dic_contactos_telefonos = ["988893649"]
    elif client_5 != -1:
        if estado.List_oit_filter_alarm[estado.i][0] in ["411458", "411459"]:
            estado.list_mail = ["apur19@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411428", "411429", "411440", "411441"]:
            estado.list_mail = [
                "bcalderon@sencico.gob.pe",
                "slopezm@sencico.gob.pe",
                "martin.espinoza@accessgeneralcommunication.com",
            ]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411446", "411447"]:
            estado.list_mail = ["rzamora@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411448", "411449"]:
            estado.list_mail = ["mzavaleta@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411424", "411425"]:
            estado.list_mail = [
                "radchiclayo@sencico.gob.pe",
                "martin.espinoza@accessgeneralcommunication.com",
            ]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411442", "411443"]:
            estado.list_mail = [
                "rsantisteban@sencico.gob.pe",
                "martin.espinoza@accessgeneralcommunication.com",
            ]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411422", "411423"]:
            estado.list_mail = ["cus28@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411444", "411445"]:
            estado.list_mail = ["khuallpa@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411434", "411435"]:
            estado.list_mail = ["craez@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411436", "411437"]:
            estado.list_mail = ["asolar@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411464", "411465"]:
            estado.list_mail = ["iquitos01@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411432", "411433"]:
            estado.list_mail = ["cmorales@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411456", "411457"]:
            estado.list_mail = [
                "ycgmadrededios@sencico.gob.pe",
                "martin.espinoza@accessgeneralcommunication.com",
            ]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411460", "411461"]:
            estado.list_mail = ["tacna36@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411454", "411455"]:
            estado.list_mail = ["jrios@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411430", "411431"]:
            estado.list_mail = ["jchavez@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411452", "411453"]:
            estado.list_mail = ["rlopez@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411462", "411463", "411438", "411439"]:
            estado.list_mail = ["puno32@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411420", "411421"]:
            estado.list_mail = ["mhuaroc@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["S411450", "S411451"]:
            estado.list_mail = ["dgonzalo@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["441847", "441850", "411426", "411427"]:
            estado.list_mail = [
                "jpalacios@sencico.gob.pe",
                "amarcelo@sencico.gob.pe",
                "martin.espinoza@accessgeneralcommunication.com",
            ]
            estado.dic_contactos_telefonos = []
        elif estado.List_oit_filter_alarm[estado.i][0] in ["411420", "411421"]:
            estado.list_mail = ["mhuaroc@sencico.gob.pe", "martin.espinoza@accessgeneralcommunication.com"]
            estado.dic_contactos_telefonos = []
    else:
        estado.list_cell, estado.list_mail, estado.dic_contactos_telefonos = obtener_contactos(estado.element)
        print("LISTA DE CORREOS RELACIONADOS :", estado.list_mail)
