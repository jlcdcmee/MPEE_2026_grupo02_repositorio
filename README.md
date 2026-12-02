# MPEE_2026 — Grupo 02 — Diagnóstico de falha de rolamento com restrição de recursos

Projeto prático da disciplina Aprendizado Profundo (MPEE_2026), grupo 02.
Autores: Jeniffer Leal Cavalcante de Castro e Wagner dos Santos Farah Junior.

## O que é

Comparação entre classificadores de falha de rolamento em motor de indução, medindo **acurácia e
custo computacional**. O trabalho de referência na mesma base atinge 95 a 97% com um modelo de mais
de 450 mil parâmetros, sem reportar tamanho, latência ou hardware. Aqui medimos esse custo e
verificamos quanto dele é necessário.

## Como reproduzir

No Windows, o arquivo `preparar_e_rodar.bat` faz tudo: localiza o Python, cria o ambiente
virtual, instala as bibliotecas, confere os dados e abre o notebook. Basta dar dois cliques.

Requer Python 3.11, 3.12 ou 3.13. As versões das bibliotecas estão fixadas em `requirements.txt`,
iguais às da execução registrada em `resultados_gpu2/resultados.json` (Python 3.13, TensorFlow 2.21.0).

Nos demais sistemas, ou para fazer à mão:

```bash
pip install -r requirements.txt
python verificar_ambiente.py
jupyter notebook Experimento1_Pareto.ipynb
```

Execute as células na ordem. Tempo estimado: 40 a 90 minutos em CPU. Para conferir rapidamente que
o ambiente funciona, mude `MODO_RAPIDO = False` para `True` na primeira célula.

O notebook grava suas saídas em `resultados/`, por cima dos arquivos que sustentam o artigo. Os números
do scikit-learn saem iguais; os das redes em Keras variam um pouco a cada execução. Para voltar aos
arquivos publicados: `git checkout -- resultados/`. O mapa de cada tabela do artigo ao seu arquivo está
em `resultados/MAPA_TABELAS.md`.

## Estrutura

| Arquivo | Conteúdo |
|---|---|
| `Experimento1_Pareto.ipynb` | Experimento completo, do carregamento às figuras |
| `dados/` | Base convertida e `FONTE.txt` com atribuição e licença |
| `preparar_dados.py` | Refaz a conversão a partir dos CSVs originais |
| `verificar_ambiente.py` | Confere bibliotecas e dados |
| `LEIA-ME.md` | Guia detalhado, decisões de projeto e limitações |
| `CHECKLIST_ESPECIFICACAO.md` | Conferência contra as exigências da disciplina |
| `CONTRIBUICOES.md` | Declaração de contribuições |
| `resultados/` | Execuções reportadas no artigo; `MAPA_TABELAS.md` liga cada tabela ao seu arquivo |
| `resultados_gpu2/` | Reexecução completa em GPU, com ambiente e somas de verificação |
| `resultados_cpu/` | Reexecução em CPU, para conferir a independência do processador |
| `artigo_access/` | Fonte LaTeX do artigo e script das figuras |

## Dados

Kumar, D. et al. (2022). *Triaxial bearing vibration dataset of induction motor under varying load
conditions*. Data in Brief 42:108315. Dados: DOI 10.17632/fm6xzxnf36.2, licença CC BY 4.0.
Detalhes e modificações em `dados/FONTE.txt`.

## Referência comparada

Ahsan, M.; Rodriguez, J.; Abdelrahem, M. (2025). *Bearing Fault Diagnosis in Induction Motors Using
Low-Cost Triaxial ADXL355 Accelerometer and a Hybrid CWT-DCNN-LSTM Model*. IEEE Access.
DOI 10.1109/ACCESS.2025.3577672.
