@echo off
chcp 65001 >nul 2>&1
setlocal EnableDelayedExpansion
cd /d "%~dp0"

echo ============================================================
echo  Experimento1_Pareto - preparacao do ambiente
echo  pasta: %CD%
echo ============================================================
echo.

rem ---------------------------------------------------------------- Python
set PY=
for %%V in (3.13 3.12 3.11) do (
  if "!PY!"=="" (
    py -%%V -c "import sys" >nul 2>&1
    if !errorlevel! equ 0 set PY=py -%%V
  )
)
if "!PY!"=="" (
  python -c "import sys; raise SystemExit(0 if (3,11) <= sys.version_info < (3,14) else 1)" >nul 2>&1
  if !errorlevel! equ 0 set PY=python
)
if "!PY!"=="" (
  echo [ERRO] Nao encontrei Python 3.11, 3.12 ou 3.13.
  echo.
  echo        As versoes fixadas em requirements.txt exigem Python 3.11 a 3.13.
  echo        Instale uma dessas versoes em python.org e rode este arquivo de novo.
  echo        Marque "Add python.exe to PATH" durante a instalacao.
  goto :fim
)
echo [1/5] Python encontrado: !PY!
!PY! --version

rem ------------------------------------------------------------- ambiente
if exist ".venv\Scripts\python.exe" (
  echo [2/5] Ambiente .venv ja existe, reaproveitando.
) else (
  echo [2/5] Criando ambiente virtual em .venv ...
  !PY! -m venv .venv
)
if not exist ".venv\Scripts\python.exe" (
  echo [ERRO] Falhou ao criar o ambiente virtual em .venv
  goto :fim
)
call ".venv\Scripts\activate.bat"

rem ---------------------------------------------------------- bibliotecas
echo [3/5] Instalando bibliotecas ^(demora alguns minutos na primeira vez^) ...
python -m pip install --upgrade pip --quiet
python -m pip install -r requirements.txt

rem confere o resultado de fato, em vez de confiar no codigo de saida
python -c "import numpy, pandas, scipy, sklearn, matplotlib, tensorflow" >nul 2>&1
if errorlevel 1 (
  echo.
  echo [ERRO] Alguma biblioteca nao importou. Detalhe:
  python -c "import numpy, pandas, scipy, sklearn, matplotlib, tensorflow"
  goto :fim
)
echo       bibliotecas ok.

rem ---------------------------------------------------------------- dados
echo.
echo [4/5] Conferindo os dados ...
if not exist "dados\sinais.npz" (
  echo       sinais.npz ausente, reconstruindo a partir dos CSVs originais ...
  python preparar_dados.py
)

rem ------------------------------------------------------------ ambiente
echo.
echo [5/5] Verificacao final
echo.
python verificar_ambiente.py
echo.

python -c "import tensorflow as tf; import sys; sys.exit(0 if tf.config.list_physical_devices('GPU') else 1)" >nul 2>&1
if !errorlevel! equ 0 (
  echo ------------------------------------------------------------
  echo  GPU reconhecida pelo TensorFlow.
  echo ------------------------------------------------------------
) else (
  echo ------------------------------------------------------------
  echo  SEM GPU: o TensorFlow vai rodar na CPU.
  echo.
  echo  Isso e esperado no Windows. O suporte a GPU no Windows
  echo  nativo terminou no TensorFlow 2.10; da versao 2.11 em
  echo  diante so ha GPU via WSL2.
  echo.
  echo  Vale menos do que parece: a parte mais pesada do notebook
  echo  e a transformada wavelet, que e NumPy puro e roda na CPU
  echo  de qualquer jeito. Os modelos tem no maximo 470 mil
  echo  parametros, entao o ganho de GPU seria modesto.
  echo ------------------------------------------------------------
)

echo.
echo ============================================================
echo  Pronto. Escolha o que fazer:
echo.
echo    1  abrir o notebook no navegador
echo    2  rodar o notebook inteiro sem abrir ^(salva a saida^)
echo    3  sair
echo ============================================================
echo.
set ESCOLHA=
set /p ESCOLHA="Opcao [1]: "
if "%ESCOLHA%"=="" set ESCOLHA=1

if "%ESCOLHA%"=="1" (
  echo.
  echo Abrindo o Jupyter. Feche esta janela para encerrar o servidor.
  python -m notebook Experimento1_Pareto.ipynb
  goto :fim
)
if "%ESCOLHA%"=="2" (
  echo.
  echo Executando tudo. Pode levar mais de uma hora.
  python -m pip install nbconvert --quiet
  python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 Experimento1_Pareto.ipynb
  if !errorlevel! equ 0 (
    echo.
    echo Concluido. Os resultados estao na pasta resultados\
  ) else (
    echo.
    echo A execucao parou com erro. Abra o notebook pela opcao 1
    echo para ver em qual celula foi.
  )
  goto :fim
)

:fim
echo.
pause
endlocal
