# -*- coding: utf-8 -*-
"""
Converte os CSVs originais da base Kumar et al. (2022) para um arquivo compacto.

So precisa rodar se a pasta dados/ estiver vazia. O resultado (dados/sinais.npz e
dados/indice.csv) ja vem junto nesta pasta, entao normalmente voce NAO precisa disto.

Base: Triaxial Bearing Vibration Dataset of Induction Motor under Varying Load Conditions
      DOI 10.17632/fm6xzxnf36.2  |  licenca CC BY 4.0
Artigo: Kumar et al., Data in Brief 42:108315, 2022. DOI 10.1016/j.dib.2022.108315
"""
import os, re, sys, glob, zipfile, urllib.request
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(AQUI, "dados")
URL = "https://data.mendeley.com/public-api/zip/fm6xzxnf36/download/2"


def baixar(destino):
    print("baixando a base do Mendeley (43 MB)...")
    os.makedirs(destino, exist_ok=True)
    zip_path = os.path.join(destino, "fm6xzxnf36.zip")
    urllib.request.urlretrieve(URL, zip_path)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(destino)
    os.remove(zip_path)
    print("download concluido")


def rotular(caminho):
    """Deduz condicao, severidade e carga a partir do nome do arquivo."""
    nome = os.path.basename(caminho).lower()
    m = re.match(r"([\d.]+)(inner|outer)-(\d+)watt", nome)
    if m:
        return m.group(2), float(m.group(1)), int(m.group(3))
    if "healthy" in nome:
        return "healthy", 0.0, 0          # carga 0 = sem carga eletrica definida
    return "desconhecida", np.nan, -1


def main(origem=None):
    origem = origem or os.path.join(AQUI, "csv_original")
    arquivos = sorted(glob.glob(os.path.join(origem, "**", "*.csv"), recursive=True))
    if not arquivos:
        baixar(origem)
        arquivos = sorted(glob.glob(os.path.join(origem, "**", "*.csv"), recursive=True))
    if not arquivos:
        raise SystemExit(f"nenhum CSV encontrado em {origem}")

    os.makedirs(PASTA_DADOS, exist_ok=True)
    sinais, indice = {}, []

    for caminho in arquivos:
        d = pd.read_csv(caminho)
        colunas = [c.strip() for c in d.columns]
        d.columns = colunas
        eixos = d[["X-axis", "Y-axis", "Z-axis"]].to_numpy(dtype="float32")
        chave = os.path.splitext(os.path.basename(caminho))[0]
        chave = re.sub(r"-[A-Za-z0-9]{6}$", "", chave)        # remove sufixo aleatorio
        condicao, severidade, carga = rotular(caminho)
        sinais[chave] = eixos
        indice.append({"arquivo": chave, "condicao": condicao, "severidade_mm": severidade,
                       "carga_W": carga, "leituras": len(eixos),
                       "duracao_s": round(len(eixos) / 10_000, 2)})
        print(f"  {chave:34s} {condicao:8s} {severidade:>4} mm  {carga:>4} W  {len(eixos):7d} leituras")

    np.savez_compressed(os.path.join(PASTA_DADOS, "sinais.npz"), **sinais)
    pd.DataFrame(indice).to_csv(os.path.join(PASTA_DADOS, "indice.csv"), index=False, encoding="utf-8")

    tamanho = os.path.getsize(os.path.join(PASTA_DADOS, "sinais.npz")) / 1e6
    print(f"\n{len(sinais)} arquivos convertidos | sinais.npz = {tamanho:.0f} MB")
    print("pasta:", PASTA_DADOS)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
