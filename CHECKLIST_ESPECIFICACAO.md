# Conferência contra a especificação da disciplina

Mapeamento de cada exigência do documento do professor (MPEE_2026, Projeto Prático de Aprendizado
Profundo) ao ponto do trabalho onde ela é atendida.

---

## 6.1 Dados e protocolo experimental

| Exigência | Situação | Onde |
|---|---|---|
| Treino, validação e teste sem vazamento | **Atendido** | Notebook, seção 4: corte cronológico dentro de cada gravação, janelas geradas dentro de cada bloco |
| Preservar a ordem temporal (séries temporais) | **Atendido** | Seção 4. O Protocolo A (seção 11.8) embaralha de propósito, por ser replicação do artigo de referência, e isso está declarado |
| Origem, licença, tamanho, atributos, classes, distribuição e limitações | **Atendido** | Seção 2 do notebook, `dados/FONTE.txt` e LEIA-ME |
| Sementes fixas | **Atendido** | `SEMENTE = 42`, aplicada a numpy, sklearn e Keras |
| Versões de bibliotecas, hardware e tempo de execução | **Atendido** | Seção 14, gravado em `resultados/resultados.json` |
| Justificar pré-processamento, normalização, aumento de dados e desbalanceamento | **Atendido** | Seção 4.1 (Decisões de pré-processamento) |
| Métricas adequadas, não apenas acurácia | **Atendido** | F1 macro, acurácia balanceada, matriz de confusão e relatório por classe (seção 10.1) |

## 6.2 Modelagem e análise

| Exigência | Situação | Onde |
|---|---|---|
| Baseline simples e abordagem de maior complexidade | **Atendido** | Seções 7 a 9: da árvore de profundidade 3 ao CWT-DCNN-LSTM |
| Pesquisar trabalhos que já usaram o dataset e avaliar como baseline | **Atendido** | Seção 1.1. O trabalho de Ahsan et al. (2025) é adotado como baseline e reimplementado |
| Comparar sob protocolo equivalente, registrando hiperparâmetros e critérios de parada | **Atendido** | Seção 10.1, tabela salva em `hiperparametros.csv` |
| Curvas de treinamento, tabelas comparativas e análise de erros | **Atendido** | Seção 10.1 (curvas), seção 10 (tabela e Pareto), seção 12 (matriz de confusão) |
| Ao menos uma ablação, análise de sensibilidade ou comparação controlada | **Atendido com folga** | Três: varredura de janela (seção 11), carga não vista (11.5) e comparação entre protocolos (11.8) |
| Discutir limitações, vieses, riscos, custo computacional e próximos passos | **Atendido** | Seção final do notebook e LEIA-ME. Custo computacional é o próprio tema do trabalho |

## 6.3 Reprodutibilidade e acesso aberto

| Exigência | Situação | Onde |
|---|---|---|
| Repositório Git com README, dependências e instruções | **Parcial** | Arquivos prontos (`LEIA-ME.md`, `requirements.txt`, `.gitignore`). **Falta criar o repositório e subir** |
| Notebook executável do carregamento às métricas | **Atendido** | `Experimento1_Pareto.ipynb`, 53 células, testado de ponta a ponta |
| Não redistribuir dados restritos; informar link e procedimento | **Atendido** | A base é CC BY 4.0, redistribuição permitida. Atribuição e modificações em `dados/FONTE.txt`; `preparar_dados.py` refaz a partir da origem |
| Resultados rastreáveis a comandos ou notebooks | **Atendido** | Tudo em `resultados/`, gerado pelo notebook |

## 7. Artigo técnico (80% da nota)

| Exigência | Situação |
|---|---|
| Até 8 páginas, **sem contar referências e apêndice**, em modelo SBC ou IEEE | **Pendente** — a exclusão é literal na especificação, seção 5: o que conta são as páginas até o fim da conclusão |
| Título, resumo, introdução, trabalhos relacionados, metodologia, experimentos, resultados e discussão, limitações, conclusão, referências | **Pendente** — o material das seções 1.1, 3, 10, 11 e 11.8 já cobre boa parte do conteúdo |
| Declaração de contribuições | **Pendente** — modelo em `CONTRIBUICOES.md` |
| Declaração de uso de IA | **Pendente** — modelo em `DECLARACAO_USO_IA.md` |
| Submissão a repositório de preprint | **Pendente** — arXiv, TechRxiv, Zenodo ou Research Square |
| Link enviado ao professor até 23h59 de 26/11/2026 | **Pendente** |

## 8 e 9. Uso de IA e integridade

| Exigência | Situação |
|---|---|
| Declarar ferramenta, finalidade, partes afetadas e verificação humana | Modelo pronto em `DECLARACAO_USO_IA.md`, **falta preencher** |
| Código sugerido por IA compreendido, testado e explicado | **Atenção**: os dois precisam conseguir explicar cada etapa do notebook |
| Identificar contribuições de todos os integrantes | Modelo em `CONTRIBUICOES.md`, **falta preencher** |
| Commits como evidência de participação | **Pendente** — os dois devem commitar no repositório |

## 10. Regras de submissão

| Exigência | Situação |
|---|---|
| Repositório nomeado `MPEE_2026_grupoNN_repositorio` | **Pendente** |
| Material de apresentação nomeado `MPEE_2026_grupoNN_apresentacao` | **Pendente** |
| Links acessíveis ao professor durante toda a avaliação | **Pendente** |

---

## Resumo do que falta

1. Criar o repositório Git com o nome exigido e subir esta pasta, com os dois integrantes commitando.
2. Escrever o artigo de até 8 páginas, sem contar referências e apêndice, em modelo SBC ou IEEE.
3. Preencher as declarações de contribuições e de uso de IA.
4. Submeter o preprint e enviar o link ao professor.
5. Preparar o material da apresentação de 01 ou 03/12.

A parte experimental e de reprodutibilidade está completa.
