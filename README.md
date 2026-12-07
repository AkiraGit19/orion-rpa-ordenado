# ORION RPA

Versión ordenada de `Automatizacion_Orion.py`. Hace lo mismo que el original, solo que el código está separado en módulos.

Corresponde a la versión del original del 07/12/2026.

## Ejecutar

```
python main.py
```

En la misma carpeta tienen que estar `clientes.xlsx`, `CACHE_IA/` y `dashboard_data.json`.

Librerías: `pip install -r requirements.txt`

## Estructura

```
main.py                 arranque y bucle principal
config.py               URLs, usuarios, grupos de WhatsApp y correos en copia
estado.py               variables compartidas
utilidades.py           reintentar_hasta_lograrlo()
ventana_control.py      ventana de pausa
inicio.py               abre Chrome, Orion, SOIT, Outlook y WhatsApp
ciclo/preparacion.py    inicio de cada vuelta
orion/lectura.py        lectura de la tabla de alarmas
orion/seleccion.py      qué alarmas se envían y cuáles son masivas
soit/consulta.py        consulta de OIT
clientes/ia.py          identificación de clientes
clientes/contactos_especiales.py   contactos de TGP, UCV y Sencico
envios/correo_outlook.py           correos
envios/whatsapp_web.py             WhatsApp
tests/                  simulador para comparar con el original
```

`github_dashboard_sync.py`, `orion_dashboard_tracker.py` y los `.html` no se tocaron.

## Cambios respecto al original

- Separado en módulos y funciones.
- Valores fijos movidos a `config.py`.
- El bloque de contactos de TGP/UCV/Sencico estaba dos veces; ahora está en una función.
- Los bucles `while True / try / except` de reintento usan `reintentar_hasta_lograrlo()`.
- Se quitó código sin uso: comentarios con código viejo, imports, `extraer_empresa_from_right` y las listas `List_All_*` y `List_name_empresa_acotado_*`.

La lógica, los tiempos, los mensajes y los destinatarios son los mismos. Se comparó con el original en una simulación de Orion, SOIT, Outlook y WhatsApp, y dio el mismo resultado.

Las credenciales siguen en el código (`inicio.py`), así que el repo debe ser privado.

## Pendientes (vienen del original)

- Si llegan más de 250 alarmas nuevas entre dos vueltas, el RPA se queda recorriendo la tabla.
- Si el mismo nodo vuelve a caer, la segunda caída no se avisa.
- No detecta teléfonos con guiones en `clientes.xlsx`.
- Sencico Tacna está como `S411450`.
- Alarmas de UCV/Sencico con OIT fuera de la lista salen sin correos del cliente.

## Prueba en producción

1. Detener el RPA original (no correr los dos a la vez).
2. Ejecutar `python main.py`.
3. Revisar que correos, WhatsApp y dashboard salgan igual que antes.
4. Si algo falla, volver a `python Automatizacion_Orion.py`.

## Simulación

```
python tests/ejecutar.py <carpeta_original> Automatizacion_Orion.py original.jsonl 0 70 > original.out
python tests/ejecutar.py . main.py ordenado.jsonl 0 70 > ordenado.out
python tests/comparar.py original ordenado
```
