# Experimento 1 — Acurácia contra custo computacional

Esta pasta contém tudo que é necessário para rodar o experimento: código, dados e guia.
Funciona em qualquer computador com Python instalado, sem baixar nada.

---

## Como rodar

```
pip install -r requirements.txt
python verificar_ambiente.py
```

Depois abra o notebook **Experimento1_Pareto.ipynb** no Jupyter, no VS Code ou no Colab e execute
as células na ordem.

**Antes da execução completa**, se quiser conferir que está tudo certo em 1 minuto: na primeira
célula de código, troque `MODO_RAPIDO = False` por `True`, rode tudo, veja terminar, e depois volte
para `False`. No modo rápido os números não valem nada — as redes treinam só 3 épocas —, ele serve
apenas para verificar que o pipeline roda.

**Tempo da execução completa:** de 40 a 90 minutos em CPU. A seção 11.8 exige GPU: são 9 treinos da rede de referência,
cerca de 30 minutos em GPU e várias horas em CPU. A parte mais lenta
é o modelo de referência (CWT-DCNN-LSTM) e a varredura de janela.

---

## O que o experimento responde

O trabalho de referência (Ahsan et al., IEEE Access 2025) atinge 95 a 97% nesta base usando
CWT + CNN profunda + três camadas LSTM, com mais de 450 mil parâmetros. Ele **não reporta tamanho do
modelo, tempo de inferência nem custo computacional**, treina um modelo separado por carga e informa
apenas acurácia de validação, sem conjunto de teste.

Este experimento compara vários classificadores sob o mesmo protocolo, medindo **acurácia e custo**,
e pergunta: qual o modelo mais barato que ainda resolve o problema?

| Seção | Conteúdo |
|---|---|
| 3 | Justificativa física da janela pelas frequências do rolamento 6204 |
| 4 | Janelamento e divisão com conjunto de teste separado |
| 5 | 42 atributos por janela (14 por eixo), no tempo e na frequência |
| 6 | Como o custo é medido |
| 7 | Modelos clássicos: árvore, KNN, SVM, Random Forest, MLP |
| 8 | Redes convolucionais 1D, compacta e média |
| 9 | CWT-DCNN-LSTM reimplementado, como âncora de comparação |
| 10 | Tabela de resultados e fronteira de Pareto |
| 11 | Sensibilidade ao tamanho da janela |
| 11.5 | Protocolo mais exigente: carga não vista no treino |
| 11.8 | **Replicação fiel do artigo**: 13 classes por carga, janela 80, divisão embaralhada |
| 12 e 13 | Matriz de confusão e resumo para o artigo |

---

## Os dados

`dados/sinais.npz` (45 MB) e `dados/indice.csv` são a base já convertida: 38 gravações, 5 milhões
de leituras, 8,4 minutos de sinal a 10 kHz nos eixos X, Y e Z.

**Origem:** Kumar, D.; Mehran, S.; Shaikh, M. Z.; Hussain, M.; Chowdhry, B. S.; Hussain, T. (2022).
*Triaxial bearing vibration dataset of induction motor under varying load conditions*.
Data in Brief 42:108315. Dados: DOI 10.17632/fm6xzxnf36.2. Licença CC BY 4.0.

| Condição | Arquivos | Tempo |
|---|---|---|
| Saudável (com e sem polia) | 2 | 23,6 s |
| Pista interna (0,7 a 1,7 mm) | 18 | 244,3 s |
| Pista externa (0,7 a 1,7 mm) | 18 | 235,5 s |

Cada falha foi registrada sob três cargas: 100 W, 200 W e 300 W.

Aquisição documentada no artigo de dados: acelerômetro MEMS **ADXL355** no mancal do lado acionado,
placa NI myRIO, **10 kHz**, valores em **g**, rolamento **6204-2Z/C3** com 8 esferas.

Se a pasta `dados/` sumir, `python preparar_dados.py` baixa a base do Mendeley e refaz a conversão.

---

## O que sai na pasta `resultados`

| Arquivo | Conteúdo |
|---|---|
| `comparacao_modelos.csv` | Tabela principal: acurácia, F1, tamanho, parâmetros, latência e tempo de treino |
| `pareto.png` | Acurácia contra tamanho e contra latência — a figura central do artigo |
| `janela_vs_impactos.png` | Quantos impactos do defeito cabem em cada tamanho de janela |
| `sensibilidade_janela.csv` e `.png` | Acurácia em função do tamanho da janela |
| `carga_nao_vista.csv` | Desempenho quando a carga de teste não aparece no treino |
| `protocolo_A_replicacao.csv` e `.png` | Replicação do artigo: publicado, nossa réplica e modelo leve |
| `comparacao_protocolos.csv` | Os dois protocolos lado a lado |
| `exemplos_cwt.png` | Imagens de wavelet de cada classe |
| `confusao_melhor_leve.png` | Matriz de confusão do melhor modelo leve |
| `resultados.json` | Tudo acima mais a configuração usada, para reprodutibilidade |

---

## Decisões de projeto que valem explicar na banca

**A janela de 1024 amostras não foi escolhida no olho.** Ela vem das frequências características do
rolamento 6204: a 1430 rpm, a passagem de esferas pela pista externa ocorre a cerca de 72 Hz, então
102 ms contêm aproximadamente 7 impactos do defeito e duas voltas completas do eixo. A seção 11
confirma essa escolha empiricamente. A janela de 80 amostras usada na referência equivale a 8 ms e
não chega a conter um impacto completo.

**Existe conjunto de teste de verdade.** Cada gravação é cortada na ordem do tempo em 70% para
treino, 15% para validação e 15% para teste, e as janelas são geradas dentro de cada bloco. O
trabalho de referência reporta apenas validação.

**As classes são equilibradas por subamostragem**, porque há 36 arquivos de falha contra 2 de
saudável. As contagens são impressas na seção 4.

**Há dois protocolos, e eles respondem perguntas diferentes.** O Protocolo A (seção 11.8) copia o
experimento do artigo — 13 classes por carga, janela de 80 amostras, janelas embaralhadas, métrica de
validação — e serve para verificar se a nossa reimplementação está correta. O Protocolo B é a
avaliação rigorosa, com conjunto de teste separado. Comparar os dois mostra quanto do desempenho
publicado depende do protocolo de avaliação.

**A latência é medida com lote unitário**, que é o cenário real de um dispositivo classificando uma
janela por vez. O custo de calcular a CWT não está incluído na latência do modelo de referência, o
que o favorece — vale dizer isso no artigo.

---

## Limitações a declarar

A rotação do eixo foi assumida em 1430 rpm, valor típico de motor de 4 polos em rede de 50 Hz, já
que o artigo de dados não a informa. Todas as frequências características dependem desse valor.

A divisão é cronológica dentro de cada gravação, então treino e teste vêm do mesmo ensaio. A seção
11.5 trata disso avaliando em carga não vista, mas uma validação entre motores diferentes exigiria
outra base.

Os dois arquivos saudáveis não têm carga declarada e por isso ficam sempre no treino na seção 11.5.

---

## Se der problema

**"nenhum CSV encontrado" ou erro ao abrir os dados** — confirme que a pasta `dados/` veio junto na
cópia, com `sinais.npz` e `indice.csv` dentro.

**Erro de memória** — reduza `JANELA` para 512 na primeira célula, ou rode as seções em blocos,
reiniciando o kernel entre elas.

**Muito lento** — ponha `MODO_RAPIDO = True` para validar o fluxo e, na execução final, considere
remover temporariamente o modelo de referência (seção 9), que é o mais caro.

**Avisos amarelos do TensorFlow** — normais, podem ser ignorados.
