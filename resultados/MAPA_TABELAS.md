# De onde sai cada número do artigo

Cada tabela de `artigo_access/artigo.tex` e o arquivo que a sustenta. Todos os valores foram
conferidos contra os CSVs, com arredondamento para uma casa decimal.

| Tabela | Conteúdo | Arquivo |
|---|---|---|
| `tab:pareto` | Acurácia e F1 macro (média ± desvio, 5 dobras, 3 classes) | `resultados/validacao_cruzada.csv` |
| `tab:pareto` | Tamanho (KB), parâmetros e latência (ms) | `resultados/comparacao_modelos.csv` |
| `tab:vc13` | Acurácia e F1 macro, 13 classes | `resultados/validacao_cruzada.csv` |
| `tab:varredura` | Random Forest e CNN compacta | `resultados/sensibilidade_janela.csv` |
| `tab:varredura` | SVM (RBF) | `resultados_gpu2/sensibilidade_janela.csv` |
| `tab:cargafora` | Random Forest e CNN compacta | `resultados/carga_nao_vista.csv` |
| `tab:cargafora` | SVM (RBF) | `resultados_gpu2/carga_nao_vista.csv` |
| `tab:protoA` | Replicação, desvio, pior, melhor, degeneradas e SVM | `resultados/protocolo_A_replicacao.csv` |
| `tab:sonda` | Sonda de representação | `resultados_gpu2/sonda_representacao.csv` |
| Figura de Pareto | Gerada por `artigo_access/figuras_do_artigo.py` | `resultados/validacao_cruzada.csv` |
| Parágrafo de reprodutibilidade (13 classes) | Diferença CNN 1D média − SVM entre execuções | `resultados_gpu2/` e `resultados_cpu/` |

## Por que há mais de uma pasta

Os modelos do scikit-learn (SVM, Random Forest, k-NN, MLP, árvore) dão os mesmos dígitos em qualquer
execução e processador. Os modelos em Keras (CNNs e CWT-DCNN-LSTM) não: a ordem das somas em ponto
flutuante varia entre CPU e GPU e entre execuções, mesmo com `SEMENTE = 42`. Por isso:

- `resultados/` guarda as execuções que o artigo reporta;
- `resultados_gpu2/` é a reexecução completa mais recente (Colab, Tesla T4, TensorFlow 2.21.0), com o
  ambiente registrado em `MANIFESTO.txt` e `resultados.json`;
- `resultados_cpu/` é a reexecução em CPU, usada para mostrar que as colunas do scikit-learn não
  dependem do processador.

Ao rodar o notebook de novo, os números do scikit-learn devem coincidir com os do artigo e os das redes
em Keras devem ficar próximos, mas não idênticos.
