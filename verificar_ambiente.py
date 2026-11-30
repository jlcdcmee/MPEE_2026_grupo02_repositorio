# -*- coding: utf-8 -*-
"""Confere bibliotecas e dados antes de rodar o notebook."""
import os, sys, importlib

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(AQUI, "dados")
NECESSARIOS = ["numpy", "pandas", "scipy", "sklearn", "matplotlib", "tensorflow"]

print("=" * 60)
print("VERIFICACAO DO AMBIENTE")
print("=" * 60)
print(f"Python {sys.version.split()[0]}")
print()

faltando = []
for nome in NECESSARIOS:
    try:
        mod = importlib.import_module(nome)
        print(f"  [ok]    {nome:12s} {getattr(mod, '__version__', '?')}")
    except ImportError:
        print(f"  [FALTA] {nome}")
        faltando.append(nome)

print()
sinais = os.path.join(PASTA_DADOS, "sinais.npz")
indice = os.path.join(PASTA_DADOS, "indice.csv")
if os.path.exists(sinais) and os.path.exists(indice):
    import pandas as pd
    d = pd.read_csv(indice)
    print(f"  [ok]    dados: {len(d)} gravacoes, {d['leituras'].sum():,} leituras "
          f"({os.path.getsize(sinais)/1e6:.0f} MB)")
else:
    print(f"  [FALTA] dados em {PASTA_DADOS}")
    print("          rode: python preparar_dados.py")

try:
    import tensorflow as tf
    gpus = tf.config.list_physical_devices("GPU")
    print(f"\n  processamento: {'GPU' if gpus else 'CPU (normal, o experimento roda assim mesmo)'}")
except Exception:
    pass

print()
print("=" * 60)
if faltando:
    print("INSTALE O QUE FALTA:")
    print("   pip install -r requirements.txt")
else:
    print("TUDO PRONTO. Abra o notebook Experimento1_Pareto.ipynb")
print("=" * 60)
