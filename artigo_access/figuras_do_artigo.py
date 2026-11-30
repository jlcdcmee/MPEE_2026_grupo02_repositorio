# -*- coding: utf-8 -*-
"""Desenha a figura da fronteira de Pareto do artigo (Figura~\\ref{fig:pareto}).

A acuracia vem das cinco dobras da execucao arquivada em ../resultados/,
que e a mesma execucao reportada na Tabela~\\ref{tab:pareto}. O custo
(tamanho e latencia) vem dessa tabela, por ser medido uma vez e nao por dobra.

O script confere, antes de desenhar, se a media de cada modelo coincide com o
valor publicado. Apontado para outra execucao, ele falha em vez de gerar uma
figura que contradiz a tabela, que foi o erro que esta rotina evita.

    python figuras_do_artigo.py
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
CV = os.path.join(AQUI, "..", "resultados", "validacao_cruzada.csv")
SAIDA = os.path.join(AQUI, "resultados", "pareto_cv.png")

# Custo e rotulo curto de cada modelo, como publicados na Tabela~\ref{tab:pareto}.
# 'media' e o valor publicado, usado so para conferir que o CSV e o da execucao
# reportada; o que vai para a figura e calculado a partir das dobras.
PUBLICADO = {
    "KNN (k=5)":                  dict(rotulo="$k$-NN",        kb=166.6,  ms=0.98,  familia="clássico",   media=98.8),
    "Random Forest (100)":        dict(rotulo="Random Forest", kb=624.2,  ms=33.08, familia="clássico",   media=98.2),
    "SVM (RBF)":                  dict(rotulo="SVM (RBF)",     kb=74.2,   ms=0.48,  familia="clássico",   media=98.1),
    "MLP (64, 32)":               dict(rotulo="MLP",           kb=88.1,   ms=0.64,  familia="clássico",   media=97.3),
    "CNN 1D compacta":            dict(rotulo="CNN compacta",  kb=94.3,   ms=14.57, familia="rede",       media=97.0),
    "CNN 1D média":               dict(rotulo="CNN média",     kb=579.6,  ms=15.93, familia="rede",       media=96.4),
    "Árvore (profundidade 3)":    dict(rotulo="Árvore",        kb=1.9,    ms=0.16,  familia="clássico",   media=87.4),
    "CWT-DCNN-LSTM (referência)": dict(rotulo="CWT-DCNN-LSTM", kb=4907.1, ms=34.54, familia="referência", media=70.2),
    "Classe majoritária":         dict(rotulo="majoritária",   kb=0.5,    ms=0.03,  familia="clássico",   media=33.3),
}

CORES = {"clássico": "#2A9D8F", "rede": "#1B4332", "referência": "#E4572E"}

# deslocamentos tentados para cada rotulo, em pontos, na ordem de preferencia
CANDIDATOS = [(7, 4), (7, -12), (-7, 4), (-7, -12), (7, 16), (7, -24),
              (-7, 16), (-7, -24), (7, 28), (-7, 28), (7, -36), (-7, -36),
              (14, 8), (-14, 8), (14, -20), (-14, -20)]


def rotular_sem_sobrepor(ax, pontos):
    """Coloca cada rotulo no primeiro deslocamento livre, medindo em pixels."""
    ax.figure.canvas.draw()
    # os proprios marcadores e suas barras ja ocupam espaco: um rotulo nao deve
    # cair em cima de outro ponto
    ocupados = [(ax.transData.transform((x, y))[0] - 7,
                 ax.transData.transform((x, y))[1] - 9,
                 ax.transData.transform((x, y))[0] + 7,
                 ax.transData.transform((x, y))[1] + 9)
                for x, y, _ in pontos]
    for x, y, texto in pontos:
        px, py = ax.transData.transform((x, y))
        # 8 pt em DejaVu Sans: cerca de 6,6 px por caractere nos pixels do
        # canvas, mais uma folga para o rotulo nao encostar no vizinho
        largura = 6.6 * len(texto) + 8
        escolha = CANDIDATOS[0]
        for dx, dy in CANDIDATOS:
            esq = px + dx if dx > 0 else px + dx - largura
            caixa = (esq, py + dy - 4, esq + largura, py + dy + 9)
            bate = any(not (caixa[2] < o[0] or caixa[0] > o[2] or
                            caixa[3] < o[1] or caixa[1] > o[3]) for o in ocupados)
            if not bate:
                escolha = (dx, dy)
                break
        dx, dy = escolha
        esq = px + dx if dx > 0 else px + dx - largura
        ocupados.append((esq, py + dy - 4, esq + largura, py + dy + 9))
        ax.annotate(texto, (x, y), fontsize=8, xytext=(dx, dy),
                    textcoords="offset points", zorder=4,
                    ha="left" if dx > 0 else "right")


def main():
    if not os.path.exists(CV):
        sys.exit(f"não encontrei {os.path.abspath(CV)}\n"
                 "Esta figura depende da validação cruzada da execução reportada.")

    cv = pd.read_csv(CV)
    tres = cv[cv["tarefa"] == "3 classes"]
    if tres.empty:
        sys.exit("o CSV não contém a tarefa de três classes")
    dobras = tres["dobra"].nunique()

    resumo = (tres.groupby("modelo")["acurácia"]
              .agg(media="mean", desvio="std").reset_index())

    # confere que este CSV e o da execucao reportada no artigo
    divergentes = []
    for _, r in resumo.iterrows():
        pub = PUBLICADO.get(r["modelo"])
        if pub is None:
            continue
        if abs(r["media"] * 100 - pub["media"]) > 0.05:
            divergentes.append(f"  {r['modelo']}: csv {r['media']*100:.2f}%, "
                               f"artigo {pub['media']:.1f}%")
    if divergentes:
        sys.exit("este CSV não é o da execução reportada no artigo:\n"
                 + "\n".join(divergentes)
                 + "\n\nAtualize a Tabela~\\ref{tab:pareto} antes de gerar a figura,"
                   "\nou aponte o script para a execução correta.")

    faltando = set(PUBLICADO) - set(resumo["modelo"])
    if faltando:
        sys.exit("modelos ausentes no CSV: " + ", ".join(sorted(faltando)))

    base = resumo.assign(
        kb=[PUBLICADO[m]["kb"] for m in resumo["modelo"]],
        ms=[PUBLICADO[m]["ms"] for m in resumo["modelo"]],
        familia=[PUBLICADO[m]["familia"] for m in resumo["modelo"]],
        rotulo=[PUBLICADO[m]["rotulo"] for m in resumo["modelo"]],
    )

    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
    paineis = [(axs[0], "kb", "tamanho do modelo (KB)"),
               (axs[1], "ms", "latência por janela (ms)")]
    for ax, col, rotulo_eixo in paineis:
        for familia, g in base.groupby("familia"):
            ax.errorbar(g[col], g["media"] * 100, yerr=g["desvio"] * 100,
                        fmt="o", ms=8, capsize=3, lw=0, elinewidth=1.2,
                        color=CORES[familia], label=familia, zorder=3)
        ax.set_xscale("log")
        ax.set_xlabel(rotulo_eixo)
        ax.set_ylabel("acurácia na validação cruzada (%)")
        ax.grid(alpha=.3, which="both")
        ax.legend(fontsize=8, loc="lower right")
        margem = (base[col].max() / base[col].min()) ** 0.14
        ax.set_xlim(base[col].min() / margem, base[col].max() * margem ** 3)
        ax.set_ylim(25, 108)

    fig.suptitle(f"Acurácia contra custo — três classes, média de {dobras} dobras "
                 "(quanto mais à esquerda e mais acima, melhor)")
    plt.tight_layout()

    # Os rotulos entram depois do tight_layout: ele muda o tamanho dos eixos, e
    # a deteccao de sobreposicao mede em pixels. Calculada antes, ela erra.
    for ax, col, _ in paineis:
        rotular_sem_sobrepor(ax, list(zip(base[col], base["media"] * 100,
                                          base["rotulo"])))
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    plt.savefig(SAIDA, dpi=150, bbox_inches="tight")
    print(f"gerado: {SAIDA} ({os.path.getsize(SAIDA)/1024:.0f} KB)")
    print(f"fonte:  {os.path.abspath(CV)}, {dobras} dobras")


if __name__ == "__main__":
    main()
