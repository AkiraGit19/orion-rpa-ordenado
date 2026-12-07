"""Compara dos ejecuciones: grabación de acciones y salida de consola. Uso: comparar.py base_a base_b"""
import difflib, json, re, sys

def eventos(r):
    return [l.rstrip("\n") for l in open(r + ".jsonl", encoding="utf-8")]

def consola(r):
    txt = open(r + ".out", encoding="utf-8").read()
    txt = re.sub(r"/tmp/rpa_sim_[^/\s]+/RPA", "<CARPETA>", txt)
    return [l for l in txt.split("\n") if not l.startswith("@@CARPETA@@")]

ok = True
for nombre, f in (("acciones", eventos), ("consola", consola)):
    a, b = f(sys.argv[1]), f(sys.argv[2])
    if a == b:
        print(f"{nombre:9s}: IDÉNTICAS ({len(a)} líneas)")
    else:
        ok = False
        d = list(difflib.unified_diff(a, b, "original", "nuevo", n=2, lineterm=""))
        print(f"{nombre:9s}: DIFERENTES ({len(a)} vs {len(b)} líneas). Primeras diferencias:")
        print("\n".join(x[:220] for x in d[:40]))
sys.exit(0 if ok else 1)
