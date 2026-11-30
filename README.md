# MPEE_2026 — Diagnóstico de falha de rolamento com restrição de recursos

> ### ⚠ Pendências de entrega
>
> 1. **Renomear este repositório.** A especificação exige o nome
>    `MPEE_2026_grupoNN_repositorio`, com o número do grupo no lugar de `NN`.
>    O nome atual é provisório. Em *Settings → General → Repository name*, ou
>    pelo terminal:
>    `gh repo rename MPEE_2026_grupoNN_repositorio`
> 2. **Convidar o professor** como colaborador, já que o repositório é
>    privado: *Settings → Collaborators → Add people*.
> 3. **Commit do segundo integrante.** A especificação pede o histórico de
>    commits como evidência de participação dos dois.
> 4. **`DECLARACAO_USO_IA.md`.** Exigida pela seção 8 da especificação. Está
>    sendo redigida à mão pelos autores e por isso ainda não foi versionada.
>    Acrescentar antes da entrega.
>
> Remover este bloco quando os quatro itens estiverem resolvidos.

Projeto prático da disciplina Aprendizado Profundo (MPEE_2026).
Autores: Jeniffer Leal Cavalcante de Castro e Wagner dos Santos Farah Junior.

## O que é

Comparação entre classificadores de falha de rolamento em motor de indução, medindo **acurácia e
custo computacional**. O trabalho de referência na mesma base atinge 95 a 97% com um modelo de mais
de 450 mil parâmetros, sem reportar tamanho, latência ou hardware. Aqui medimos esse custo e
verificamos quanto dele é necessário.

## Como reproduzir

No Windows, o arquivo `preparar_e_rodar.bat` faz tudo: localiza o Python, cria o ambiente
virtual, instala as bibliotecas, confere os dados e abre o notebook. Basta dar dois cliques.

Nos demais sistemas, ou para fazer à mão:

```bash
pip install -r requirements.txt
python verificar_ambiente.py
jupyter notebook Experimento1_Pareto.ipynb
```

Execute as células na ordem. Tempo estimado: 40 a 90 minutos em CPU. Para conferir rapidamente que
o ambiente funciona, mude `MODO_RAPIDO = False` para `True` na primeira célula.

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
| `DECLARACAO_USO_IA.md` | Declaração de uso de IA generativa |
| `resultados/` | Gerado pelo notebook: tabelas, figuras e JSON |

## Dados

Kumar, D. et al. (2022). *Triaxial bearing vibration dataset of induction motor under varying load
conditions*. Data in Brief 42:108315. Dados: DOI 10.17632/fm6xzxnf36.2, licença CC BY 4.0.
Detalhes e modificações em `dados/FONTE.txt`.

## Referência comparada

Ahsan, M.; Rodriguez, J.; Abdelrahem, M. (2025). *Bearing Fault Diagnosis in Induction Motors Using
Low-Cost Triaxial ADXL355 Accelerometer and a Hybrid CWT-DCNN-LSTM Model*. IEEE Access.
DOI 10.1109/ACCESS.2025.3577672.
