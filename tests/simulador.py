"""
Entorno simulado para ejecutar el RPA (original u ordenado) sin Orion, SOIT, Outlook ni WhatsApp reales.

Reemplaza:
  - Chrome (selenium.webdriver.Chrome) por un navegador falso con páginas que imitan la estructura real
  - el reloj (time.time, time.sleep, datetime.now) por un reloj controlado
  - input(), tkinter, el modelo de IA (sentence_transformers / torch) y los módulos del dashboard
Graba cada acción del RPA (páginas abiertas, clics, textos escritos, registros del dashboard)
para comparar dos versiones del RPA paso a paso.
"""
import builtins
import datetime as _dt_real
import hashlib
import json
import os
import sys
import threading
import time as _time_mod
import types
from collections import namedtuple

import numpy as np

# ===================================================================== grabación
class Grabadora:
    def __init__(self, ruta):
        self.f = open(ruta, "w", encoding="utf-8")
        self.lock = threading.Lock()
        self.busquedas = 0

    def __call__(self, *evento):
        with self.lock:
            self.f.write(json.dumps(evento, ensure_ascii=False, default=str) + "\n")

    def cerrar(self):
        self.f.flush()
        self.f.close()


GRAB = None
LIMITE_BUSQUEDAS = 3_000_000   # protección contra bucles infinitos del RPA


class FinSimulacion(BaseException):
    """Detiene el RPA al terminar el escenario (no la atrapan los 'except Exception')."""


def abortar(motivo):
    GRAB("ABORTADO", motivo)
    GRAB.cerrar()
    sys.stdout.flush()
    os._exit(3)


# ===================================================================== reloj
class Reloj:
    def __init__(self, inicio):
        self.t = inicio.timestamp()

    def time(self):
        return self.t

    def sleep(self, s):
        self.t += float(s)


RELOJ = None


class FakeDatetime(_dt_real.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls.fromtimestamp(RELOJ.t, tz)


def instalar_reloj(inicio):
    global RELOJ
    RELOJ = Reloj(inicio)
    _time_mod.time = RELOJ.time
    _time_mod.sleep = RELOJ.sleep
    shim = types.ModuleType("datetime")
    for k in dir(_dt_real):
        if not k.startswith("__"):
            setattr(shim, k, getattr(_dt_real, k))
    shim.datetime = FakeDatetime
    sys.modules["datetime"] = shim


# ===================================================================== IA falsa
DIM = 96


def _vector(texto):
    v = np.zeros(DIM, dtype=np.float32)
    t = f"  {str(texto).upper()}  "
    for i in range(len(t) - 2):
        h = int(hashlib.md5(t[i:i + 3].encode()).hexdigest(), 16)
        v[h % DIM] += 1.0
    n = np.linalg.norm(v)
    return v / n if n else v


TopK = namedtuple("TopK", "values indices")


class FakeTensor:
    def __init__(self, arr):
        self.a = np.asarray(arr, dtype=np.float32)

    shape = property(lambda self: tuple(self.a.shape))

    def cpu(self):
        return self

    def numpy(self):
        return self.a

    def __getitem__(self, i):
        return FakeTensor(self.a[i])

    def topk(self, k):
        idx = np.argsort(-self.a, kind="stable")[:k]
        return TopK([float(x) for x in self.a[idx]], [int(i) for i in idx])


class FakeSentenceTransformer:
    def __init__(self, nombre):
        GRAB("IA_MODELO", os.path.basename(str(nombre)))

    def encode(self, textos, convert_to_tensor=False, normalize_embeddings=False):
        if isinstance(textos, str):
            return FakeTensor(_vector(textos))
        return FakeTensor(np.stack([_vector(t) for t in textos]))

    def save(self, ruta):
        os.makedirs(ruta, exist_ok=True)
        open(os.path.join(ruta, "config.json"), "w").write("{}")


def fake_cos_sim(a, b):
    a2 = a.a.reshape(1, -1) if a.a.ndim == 1 else a.a
    return FakeTensor(a2 @ b.a.T)


def instalar_ia():
    st = types.ModuleType("sentence_transformers")
    st.SentenceTransformer = FakeSentenceTransformer
    util = types.ModuleType("sentence_transformers.util")
    util.cos_sim = fake_cos_sim
    st.util = util
    torch = types.ModuleType("torch")
    torch.from_numpy = lambda arr: FakeTensor(arr)
    sys.modules.update({"sentence_transformers": st, "sentence_transformers.util": util, "torch": torch})


# ===================================================================== dashboard falso
class _Ciclos:
    n = 0
    maximo = 0
    segundos = 60


def instalar_dashboard():
    tracker = types.ModuleType("orion_dashboard_tracker")

    def registrar_envio(tipo, asunto="", detalle="", referencia="", cantidad=1):
        GRAB("DASHBOARD", tipo, asunto, detalle, referencia, cantidad)
        return {}

    tracker.registrar_envio = registrar_envio
    sync = types.ModuleType("github_dashboard_sync")

    def sync_dashboard(force=False):
        GRAB("SYNC", force)
        if force:                         # se llama al inicio de cada vuelta del bucle principal
            _Ciclos.n += 1
            if _Ciclos.n > _Ciclos.maximo:
                raise FinSimulacion()
            RELOJ.sleep(_Ciclos.segundos)  # el tiempo avanza igual en ambas versiones
            ESCENARIO.al_iniciar_ciclo(_Ciclos.n, RELOJ.t)
        return True, f"ciclo {_Ciclos.n}"

    sync.sync_dashboard = sync_dashboard
    sync.sync_async = lambda: GRAB("SYNC_ASYNC")
    sys.modules.update({"orion_dashboard_tracker": tracker, "github_dashboard_sync": sync})


# ===================================================================== tkinter falso
def instalar_tkinter():
    tk = types.ModuleType("tkinter")
    ttk = types.ModuleType("tkinter.ttk")

    class _W:
        def __init__(self, *a, **k): pass
        def __getattr__(self, n): return lambda *a, **k: None

    tk.Tk = _W
    tk.StringVar = _W
    ttk.Label = ttk.Button = ttk.Frame = _W
    tk.ttk = ttk
    sys.modules.update({"tkinter": tk, "tkinter.ttk": ttk})


# ===================================================================== navegador falso
from selenium.common.exceptions import NoSuchElementException, TimeoutException  # noqa: E402
import selenium.webdriver  # noqa: E402
import selenium.webdriver.support.ui  # noqa: E402

ESCENARIO = None
WA = '//*[@id="app"]/div/div/div[3]/div/div[2]/div[1]/div/span/div/span/div/div/div/div[1]/div/div[3]/div[2]'
CONTACTOS_VARIADOS = True
WA_FOOTER = '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div'
XP_FILA = '//*[@id="ext-gen54"]/div['
XP_PAGINA = '//input[contains(@class,"x-tbar-page-number")]'
XP_SIGUIENTE = '//button[contains(@class, "x-tbar-page-next")]'


class Elemento:
    def __init__(self, nav, pagina, xpath, texto="", valor=None, al_clic=None):
        self.nav, self.pagina, self.xpath = nav, pagina, xpath
        self.text, self._valor, self._al_clic = texto, valor, al_clic

    def get_attribute(self, nombre):
        return self._valor if nombre == "value" else None

    def is_displayed(self):
        return True

    def is_enabled(self):
        return True

    def click(self):
        GRAB("CLIC", self.pagina, self.xpath)
        if self._al_clic:
            self._al_clic()

    def send_keys(self, *teclas):
        GRAB("ESCRIBE", self.pagina, self.xpath, [str(t) for t in teclas])
        self.nav.al_escribir(self, teclas)


class SwitchTo:
    def __init__(self, nav):
        self.nav = nav

    def window(self, h):
        GRAB("PESTAÑA", h)
        self.nav.actual = h

    @property
    def active_element(self):
        return Elemento(self.nav, self.nav.tipo(), "ACTIVO")


class FakeChrome:
    def __init__(self, *a, **k):
        self.window_handles = ["h0"]
        self.urls = {"h0": "about:blank"}
        self.actual = "h0"
        self.switch_to = SwitchTo(self)
        self.pagina_orion = 1
        self.soit_logueado = False
        self.wa_busqueda = ""
        self.wa_chat = ""
        GRAB("CHROME")

    # ---------- navegación
    def tipo(self):
        u = self.urls[self.actual]
        if "orion" in u: return "orion"
        if "/saf/" in u: return "soit"
        if "outlook" in u: return "outlook"
        if "whatsapp" in u: return "whatsapp"
        return "otra"

    def maximize_window(self):
        GRAB("MAXIMIZAR")

    def get(self, url):
        GRAB("ABRE", self.actual, url)
        self.urls[self.actual] = url
        if "orion" in url:
            self.pagina_orion = 1

    def refresh(self):
        GRAB("REFRESCA", self.tipo())
        if self.tipo() == "orion":
            self.pagina_orion = 1
        if self.tipo() == "whatsapp":
            self.wa_busqueda, self.wa_chat = "", ""

    def execute_script(self, js):
        GRAB("JS", self.actual, js)
        if js.startswith("window.open"):
            url = js.split("'")[1]
            h = f"h{len(self.window_handles)}"
            self.window_handles.append(h)
            self.urls[h] = url

    # ---------- escritura (efectos en las páginas)
    def al_escribir(self, el, teclas):
        if el.pagina == "whatsapp" and el.xpath.startswith("//input"):
            self.wa_busqueda = "".join(str(t) for t in teclas)

    # ---------- búsqueda de elementos
    def find_elements(self, by, xp):
        try:
            return [self.find_element(by, xp)]
        except NoSuchElementException:
            return []

    def find_element(self, by, xp):
        GRAB.busquedas += 1
        if GRAB.busquedas > LIMITE_BUSQUEDAS:
            abortar(f"posible bucle infinito buscando {xp} en {self.tipo()}")
        GRAB("BUSCA", self.tipo(), xp)
        el = getattr(self, "_buscar_" + self.tipo(), lambda x: None)(xp)
        if el is None:
            raise NoSuchElementException(xp)
        return el

    def _buscar_orion(self, xp):
        if xp in ('//*[@id="content"]', '//*[@id="alertGrid"]/div[2]/h1'):
            return Elemento(self, "orion", xp)
        if xp == '//*[@id="user-menu-dropdown"]/span[2]':
            return Elemento(self, "orion", xp, "Usuario.Prueba")
        if xp == XP_PAGINA:
            return Elemento(self, "orion", xp, valor=str(self.pagina_orion))
        if xp == XP_SIGUIENTE:
            def siguiente():
                self.pagina_orion += 1
            return Elemento(self, "orion", xp, al_clic=siguiente)
        if xp.startswith(XP_FILA):
            n = int(xp[len(XP_FILA):].split("]")[0])
            filas = ESCENARIO.filas_orion(RELOJ.t)
            pos = (self.pagina_orion - 1) * 250 + n - 1
            if n < 1 or n > 250 or pos >= len(filas):
                return None
            nombre, hora, asignado = filas[pos]
            if '@automation="Acknowledge"' in xp:     # botón para asignarse la alarma
                if asignado != "Acknowledge":
                    return None
                return Elemento(self, "orion", xp, al_clic=lambda: ESCENARIO.asignar(nombre, hora, "usuario.prueba"))
            if "/td[5]/" in xp: return Elemento(self, "orion", xp, nombre)
            if "/td[7]/" in xp: return Elemento(self, "orion", xp, hora)
            if "/td[8]/" in xp: return Elemento(self, "orion", xp, asignado)
        return None

    def _buscar_soit(self, xp):
        url = self.urls[self.actual]
        if xp in ('//*[@id="id_user"]', '//*[@id="id_passwd"]') and not self.soit_logueado:
            return Elemento(self, "soit", xp)
        if xp == '//*[@id="sign-in"]' and not self.soit_logueado:
            def entrar():
                self.soit_logueado = True
            return Elemento(self, "soit", xp, al_clic=entrar)
        if xp == '//*[@id="site-name2"]' and self.soit_logueado:
            return Elemento(self, "soit", xp)
        if "/oit/ver/" in url and xp.startswith('//*[@id="changelist"]'):
            oit = url.rstrip("/").split("/")[-1]
            datos = ESCENARIO.SOIT.get(oit)
            if not datos:
                return None
            return Elemento(self, "soit", xp, datos[0] if xp.endswith("td[2]") else datos[1])
        return None

    def _buscar_outlook(self, xp):
        if xp == '//*[@id="588"]/button[1]/span[2]':
            return Elemento(self, "outlook", xp)
        return None

    def _buscar_whatsapp(self, xp):
        fijos = ['//*[@id="side"]/div[1]/div/div/div/div/div[1]',
                 '//*[@id="side"]/div[1]/div/div/div/div/div/div/div[3]/div/button',
                 '//*[@id="app"]/div/div/div[3]/div/div[3]/header/header/div/span/div/div[2]/span/div/button/div/div/div[1]/span',
                 '//*[@id="app"]/div/div/div[3]/div/div[3]/header/header/div/span/div/span/div/span/div/button',
                 "//input[@role='textbox' and @aria-label='Buscar un chat o iniciar uno nuevo']",
                 "//input[@role='textbox' and @aria-label='Buscar nombre, núm. o @nombre de usuario']"]
        if xp in fijos:
            return Elemento(self, "whatsapp", xp)
        if xp.startswith(WA_FOOTER):     # el cuadro de mensaje solo existe con un chat abierto
            return Elemento(self, "whatsapp", xp) if self.wa_chat else None
        if xp.startswith('//*[@id="pane-side"]/div[1]/div/div/div[2]'):
            def abrir():
                self.wa_chat = self.wa_busqueda
            return Elemento(self, "whatsapp", xp, self.wa_busqueda, al_clic=abrir)
        b = self.wa_busqueda
        if b.isdigit():
            if b in ESCENARIO.SIN_WHATSAPP:
                return Elemento(self, "whatsapp", xp) if xp == WA + "/div/div/div/h2/span" else None
            formato = f"+51 {b[:3]} {b[3:6]} {b[6:]}"
            # WhatsApp muestra el resultado en distintos lugares según el tipo de contacto
            variantes = [WA + "/div[2]/div[2]/div/div/span",        # número desconocido sin foto
                         WA + "/div[2]/div[2]/div[1]/div/span",     # desconocido con foto o @usuario
                         WA + "/div[2]/div[2]/div[2]/div/span",     # debajo de "Coincide con este número"
                         WA + "/div/div/div/div/div/div[2]/div[1]/div/div/span/div/div/span"]  # contacto guardado
            esperado = variantes[int(b[-1]) % 4] if CONTACTOS_VARIADOS else variantes[0]
            if xp == esperado:
                def abrir_contacto():
                    self.wa_chat = formato
                return Elemento(self, "whatsapp", xp, formato, al_clic=abrir_contacto)
        if xp == '//*[@id="main"]/header/div[1]/div[2]/div/div/div/div/div/span':
            return Elemento(self, "whatsapp", xp, self.wa_chat) if self.wa_chat else None
        return None


class FakeWait:
    def __init__(self, driver, timeout, *a, **k):
        self.driver, self.timeout = driver, timeout

    def until(self, condicion, mensaje=""):
        fin = RELOJ.t + self.timeout
        while True:
            try:
                r = condicion(self.driver)
                if r:
                    return r
            except NoSuchElementException:
                pass
            if RELOJ.t >= fin:
                raise TimeoutException(mensaje)
            RELOJ.sleep(0.5)


def instalar_selenium():
    selenium.webdriver.Chrome = FakeChrome
    selenium.webdriver.support.ui.WebDriverWait = FakeWait


# ===================================================================== entrada del usuario
def instalar_input(respuestas):
    cola = list(respuestas)

    def fake_input(prompt=""):
        print(prompt, end="")
        r = cola.pop(0)
        print(r)
        GRAB("INPUT", prompt, r)
        return r

    builtins.input = fake_input


def instalar_todo(ruta_grabacion, escenario, inicio, ciclos, respuestas):
    global GRAB, ESCENARIO
    GRAB = Grabadora(ruta_grabacion)
    ESCENARIO = escenario
    _Ciclos.maximo = ciclos
    import pandas  # noqa: F401  (se importa antes de cambiar el reloj)
    import rapidfuzz  # noqa: F401
    instalar_reloj(inicio)
    instalar_ia()
    instalar_dashboard()
    instalar_tkinter()
    instalar_selenium()
    instalar_input(respuestas)
