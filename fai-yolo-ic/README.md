# Generalização de métodos de visão computacional para detecção de FAIs sob variação da GD

Iniciação científica: **Avaliação da Generalização de Métodos Baseados em Visão Computacional
para Detecção de Faltas de Alta Impedância sob Variação da Geração Distribuída**.

Os dados vêm de simulações de uma rede elétrica. Aplica-se a transformada de Fourier, geram-se
matrizes e, a partir delas, heatmaps usados para treinar YOLO (e uma CNN ResNet18 em alguns testes)
em duas tarefas: **detecção** da FAI e **localização** (classificação por região da rede).

## Pipeline

```
simulação (.mat) -> Fourier -> matrizes -> heatmaps -> YOLO / CNN -> acurácia, AIC/BIC
```

Variações de entrada testadas:

- **Sinal**: tensão (fases A, B, C) e corrente (fases A, B, C e neutro)
- **Tipo**: amplitude ou ângulo
- **Harmônicos**: 7 ou 100 (na localização também faixas como 12 a 16 e 12 a 49)
- **Modo da imagem**: Log, Normalizada, Sem Fundamental

## Estrutura

```
src/        scripts (00_planilha_para_csv.py, train_yolo_cls.py)
notebooks/  preparo de dados, detecção e localização no Colab
data/       guia de acesso aos dados e regioes_4.csv (barra -> região)
results/
  deteccao/     CSVs dos experimentos de detecção
  localizacao/  CSVs dos experimentos de localização
  raw/          planilha de referência com os dados das duas tarefas
```

Os [notebooks do Colab](notebooks/README.md) documentam as etapas de preparo de dados, treino e avaliação.

## Acesso aos dados de simulação

Os dados usados nas simulações ficam no Google Drive com acesso restrito. Para
reexecutar os experimentos a partir desses dados, solicite acesso à equipe do projeto
e siga o [guia de configuração dos dados](data/README.md).

A [planilha de resultados](results/raw/Resultados_IC.xlsx) e os CSVs de detecção e
localização estão versionados no GitHub. A geração das tabelas a partir da planilha
pode ser feita com os arquivos do repositório.

## Resultados (`results/`)

Gerados por `python src/00_planilha_para_csv.py`. Acurácias estão em % nos CSVs de localização e
ruído; em `deteccao_6x6.csv` estão como fração (0 a 1), como na planilha.

| Arquivo | Conteúdo |
|---|---|
| [`deteccao_6x6.csv`](results/deteccao/deteccao_6x6.csv) | 504 configurações (sinal, tipo, harmônicos, modo) x 6 conjuntos de treino x 6 de teste, com média e status (`Valido`/`K`) |
| [`ruido.csv`](results/deteccao/ruido.csv) | P3-C2, corrente fase B, 7 harmônicos, normalizada: conjunto de teste e SNR do teste x SNR do treino (sem ruído, 30, 45, 60 dB) |
| [`localizacao_n_regioes.csv`](results/localizacao/localizacao_n_regioes.csv) | acurácia por número de regiões (3, 4, 5, 6, 33) e conjunto de teste |
| [`localizacao_yolo_por_barra.csv`](results/localizacao/localizacao_yolo_por_barra.csv) | YOLO 4 regiões por barra de medição (Normalizada/Log, AIC, BIC) |
| [`localizacao_harmonicas_mult3.csv`](results/localizacao/localizacao_harmonicas_mult3.csv) | mesmo teste com harmônicas 3, 6, 9, 12, 15 |
| [`localizacao_cnn_vs_yolo.csv`](results/localizacao/localizacao_cnn_vs_yolo.csv) | CNN vs YOLO por sinal (treino P3-C2) |
| [`localizacao_4regioes_matriz.csv`](results/localizacao/localizacao_4regioes_matriz.csv) | matriz treino x teste, corrente fases C e A, 100 harmônicos, normalizada |
| [`localizacao_ruido_matrizes.csv`](results/localizacao/localizacao_ruido_matrizes.csv) | 3 matrizes de localização (30, 45 e 60 dB), com 6 modelos nas linhas e 6 conjuntos de teste nas colunas |
| [`localizacao_ruido_por_cenario.csv`](results/localizacao/localizacao_ruido_por_cenario.csv) | localização com corrente da fase C, 100 harmônicos, normalizada, nos blocos P3-C2 e P2-C2, com condições sem ruído e a 30, 45 e 60 dB |
| [`modos_imagem_aic_bic.csv`](results/localizacao/modos_imagem_aic_bic.csv) | modos de imagem x escala, ordenados por AIC |

Nas matrizes de localização com ruído, `modelo` identifica o modelo pelo cenário
da linha, e `conjunto_teste` identifica o cenário avaliado na coluna. As acurácias
estão em %. Nas três matrizes, a média das 36 células
foi de 38,80% (30 dB), 53,04% (45 dB) e 66,02% (60 dB).

## Resultados preliminares (detecção)

- Na diagonal (treino e teste no mesmo conjunto) a acurácia fica em ~0,997; fora dela cai.
- Treinar em **P1-C2** generaliza mal (média 0,795, contra 0,90 a 0,93 nos outros) e testar em P1-C2
  derruba todos os modelos. Muitos valores ficam em ~0,665.
- 100 harmônicos (média 0,913) superam 7 (0,878); tensão (0,913) supera corrente (0,882); os modos de
  imagem diferem pouco (Log 0,906, Sem Fundamental 0,892, Normalizada 0,888).
- 107 das 504 configurações têm status `Valido`, 75 delas com 100 harmônicos.

## Pendências

- [ ] Definir o que são P1 a P3 e C1 e C2 (níveis de GD? cenários?)
- [ ] Confirmar a orientação das matrizes (linha = treino, coluna = teste) em `ruido.csv` e `localizacao_4regioes_matriz.csv`
- [ ] Documentar o critério de `Valido` vs `K` e da coluna `conjuntos_que_derrubam`
- [ ] Confirmar que a linha "P3 - C3 / 33 regiões" da planilha é na verdade P3-C2
- [ ] Em `ruido.csv`, os valores sem ruído estavam como fração e foram convertidos para %
- [ ] Portar os notebooks (pipeline, treino, AIC/BIC) para `src/`
- [ ] Escolher a licença

## Como reproduzir as tabelas

```bash
pip install -r requirements.txt
python src/00_planilha_para_csv.py
```
