import hashlib
import re

import numpy as np
import pandas as pd
from rapidfuzz import fuzz
from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

from config import BASE_DIR

# Se cargan en inicializar_ia()
model = None
df = None
empresas = None
empresas_limpias = None
embeddings = None


def extraer_empresa(texto):

    if " - " in texto:
        return texto.split(" - ")[0].strip()

    return texto.strip()


CACHE_IA_DIR = BASE_DIR / "CACHE_IA"
MODELO_DIR = CACHE_IA_DIR / "modelo"
CLIENTES_CACHE = CACHE_IA_DIR / "clientes.pkl"
CLIENTES_HASH = CACHE_IA_DIR / "clientes_hash.txt"
EMBEDDINGS_CACHE = CACHE_IA_DIR / "embeddings.npy"
RUTA_CLIENTES = BASE_DIR / "clientes.xlsx"


def calcular_hash_archivo(ruta):
    sha256 = hashlib.sha256()

    with open(ruta, "rb") as archivo:
        for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
            sha256.update(bloque)

    return sha256.hexdigest()


def cache_clientes_valido(ruta_excel):
    if not CLIENTES_CACHE.exists():
        return False

    if not CLIENTES_HASH.exists():
        return False

    try:
        hash_actual = calcular_hash_archivo(ruta_excel)
        hash_guardado = CLIENTES_HASH.read_text(encoding="utf-8").strip()

        return hash_actual == hash_guardado

    except Exception as exc:
        print("No se pudo validar CACHE de clientes:", exc)
        return False


def guardar_hash_clientes(ruta_excel):
    hash_actual = calcular_hash_archivo(ruta_excel)

    CLIENTES_HASH.write_text(hash_actual, encoding="utf-8")


def embeddings_cache_valido(cantidad_empresas):
    if not EMBEDDINGS_CACHE.exists():
        return False

    try:
        datos = np.load(EMBEDDINGS_CACHE, mmap_mode="r")

        return datos.ndim == 2 and datos.shape[0] == cantidad_empresas

    except Exception as exc:
        print("No se pudo validar CACHE de embeddings:", exc)
        return False


ABREVIATURAS = {
    "S.A": " ",
    "SAC": " ",
    "S.A.C": " ",
    "S.A.A": " ",
    "SRL": " ",
    "EIRL": " ",
    "LTDA": " ",
    "CIA": " ",
    "COMPANIA": " ",
    "CORPORACION": " ",
    "CORP": " ",
}


def limpiar(texto):

    if pd.isna(texto):
        return ""

    texto = str(texto).upper()

    texto = texto.replace("-", " ")
    texto = texto.replace("_", " ")

    texto = re.sub(r"[^A-Z0-9 ]", " ", texto)

    for k, v in ABREVIATURAS.items():
        texto = texto.replace(k, v)

    texto = re.sub(r"\s+", " ", texto)

    return texto.strip()


def extraer_celulares(texto):

    texto = str(texto)

    texto = re.sub(r"(\d{3})\s+(\d{3})\s+(\d{3})", r"\1\2\3", texto)

    texto = texto.replace("-", " ")

    celulares = re.findall(r"\b9\d{8}\b", texto)

    return celulares


PALABRAS_BASURA = [
    "DBA",
    "DBI",
    "TDA",
    "CID",
    "NODE",
    "NODO",
    "GPON",
    "OLT",
    "PUERTO",
    "ALARMA",
    "STATUS",
    "DOWN",
    "UP",
    "S",
    "PR",
    "TX",
]


def limpiar_avanzado(texto):

    texto = limpiar(texto)

    texto = re.sub(r"\bS\d+\b", " ", texto)

    texto = re.sub(r"\b\d+\b", " ", texto)

    palabras = []

    for p in texto.split():

        if p not in PALABRAS_BASURA:

            if len(p) > 2:

                palabras.append(p)

    return " ".join(palabras)


def buscar_empresa(texto):

    texto = limpiar_avanzado(texto)

    emb = model.encode(texto, convert_to_tensor=True, normalize_embeddings=True)

    similitudes = cos_sim(emb, embeddings)[0]

    mejores = similitudes.topk(k=10)

    mejor_empresa = ""
    mejor_score = 0

    print("\nTop 20 candidatos:\n")

    for indice, score in zip(mejores.indices, mejores.values):

        indice = int(indice)

        empresa = empresas[indice]
        empresa_limpia = empresas_limpias[indice]

        fuzzy = fuzz.token_set_ratio(texto, empresa_limpia)

        score_final = float(score) * 100 * 0.75 + fuzzy * 0.25

        print(f"{empresa}")
        print(f"Embedding : {float(score)*100:.2f}")
        print(f"RapidFuzz: {fuzzy:.2f}")
        print(f"Final     : {score_final:.2f}")
        print("-" * 50)

        if score_final > mejor_score:
            mejor_score = score_final
            mejor_empresa = empresa

    print("\n==============================")
    print("MEJOR COINCIDENCIA")
    print("==============================")
    print("Empresa :", mejor_empresa)
    print(f"Score   : {mejor_score:.2f}")

    return mejor_empresa, mejor_score


def obtener_contactos(cliente):

    filas = df[df["CLIENTE"].fillna("") == cliente]

    telefonos = []
    correos = []
    contactos_telefonos = {}

    for _, fila in filas.iterrows():
        contacto = str(fila["CONTACTO"]).strip()
        numero = fila["NÚMERO DE CONTACTO"]

        telefonos.extend(extraer_celulares(numero))

        for n in extraer_celulares(numero):
            if n not in contactos_telefonos:
                contactos_telefonos[n] = contacto
        correo = str(fila["CORREO ELECTRÓNICO"]).strip()

        if correo and correo.lower() != "nan":
            correos.append(correo)

    telefonos = list(dict.fromkeys(telefonos))
    correos = list(dict.fromkeys(correos))

    return telefonos, correos, contactos_telefonos


def extraer_OITs(texto):
    patron = r"(?<!\d)S?(\d{6})(?!\d)"
    return re.findall(patron, texto.upper())


def inicializar_ia():
    """Carga el modelo, clientes.xlsx y los embeddings (usa CACHE_IA)."""
    global model, df, empresas, empresas_limpias, embeddings
    CACHE_IA_DIR.mkdir(parents=True, exist_ok=True)
    print("========================================")
    print("INICIALIZACION DE INTELIGENCIA ARTIFICIAL")
    print("========================================")

    if (MODELO_DIR / "config.json").exists():

        print("Cargando modelo BAAI/bge-m3 desde CACHE local...")

        model = SentenceTransformer(str(MODELO_DIR))

        print("Modelo local cargado.")

    else:

        print("Modelo BAAI/bge-m3 no encontrado localmente.")
        print("Descargando modelo por primera vez...")

        model = SentenceTransformer("BAAI/bge-m3")

        print("Guardando modelo en CACHE_IA/modelo...")

        MODELO_DIR.mkdir(parents=True, exist_ok=True)

        model.save(str(MODELO_DIR))

        print("Modelo guardado correctamente.")

    print("Modelo cargado.")
    print("")
    print("========================================")
    print("BASE DE CLIENTES")
    print("========================================")

    if not RUTA_CLIENTES.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {RUTA_CLIENTES}")

    if cache_clientes_valido(RUTA_CLIENTES):

        print("clientes.xlsx no ha cambiado.")
        print("Cargando clientes desde CACHE...")

        df = pd.read_pickle(CLIENTES_CACHE)

        print(f"Clientes cargados desde CACHE: {len(df)}")

    else:

        print("CACHE de clientes no existe o está desactualizado.")
        print("Leyendo clientes.xlsx...")

        df = pd.read_excel(RUTA_CLIENTES)

        df["CLIENTE"] = df["CLIENTE"].ffill()

        print(f"Empresas cargadas desde Excel: {len(df)}")

        print("Guardando clientes.pkl...")

        df.to_pickle(CLIENTES_CACHE)

        guardar_hash_clientes(RUTA_CLIENTES)

        print("CACHE de clientes actualizado.")

    empresas = df["CLIENTE"].fillna("").astype(str).tolist()

    print(f"Registros de empresas disponibles: {len(empresas)}")

    empresas_limpias = [limpiar(x) for x in empresas]

    print("")
    print("========================================")
    print("EMBEDDINGS")
    print("========================================")

    if embeddings_cache_valido(len(empresas_limpias)):

        print("Embeddings encontrados en CACHE.")
        print("Cargando embeddings.npy...")

        import torch

        embeddings_np = np.load(EMBEDDINGS_CACHE)

        embeddings = torch.from_numpy(embeddings_np)

        print(f"Embeddings cargados: {embeddings.shape}")

    else:

        print("Embeddings no encontrados o desactualizados.")
        print("Generando embeddings...")

        embeddings = model.encode(empresas_limpias, convert_to_tensor=True, normalize_embeddings=True)

        print(f"Embeddings generados: {embeddings.shape}")

        print("Guardando embeddings.npy...")

        np.save(EMBEDDINGS_CACHE, embeddings.cpu().numpy())

        print("Embeddings guardados correctamente.")

    print("")
    print("========================================")
    print("CACHE IA LISTA")
    print("========================================")
    print(f"Modelo     : {MODELO_DIR}")
    print(f"Clientes   : {CLIENTES_CACHE}")
    print(f"Hash Excel : {CLIENTES_HASH}")
    print(f"Embeddings : {EMBEDDINGS_CACHE}")
    print("========================================")
    print("")
