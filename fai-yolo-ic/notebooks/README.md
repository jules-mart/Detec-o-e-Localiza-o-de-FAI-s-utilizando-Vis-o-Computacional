# Notebooks dos experimentos de FAI

Os notebooks foram exportados do Google Colab. Os caminhos de entrada e saída refletem
a organização do Drive usada em cada experimento. Antes de executar, monte o Drive no
Colab e ajuste os caminhos em `/content/drive/MyDrive/` para as pastas da sua cópia.
Consulte a [estrutura dos dados](../data/README.md) para localizar as simulações e o
mapeamento de barras.

## Ordem sugerida

Para **detecção**, gere as matrizes e os mapas de calor, inclua os exemplos sem FAI
quando necessário e treine o YOLO. Com os mapas de calor prontos, comece direto no treino.

Para **localização**, use os experimentos por barra se partir das simulações ou monte
as divisões por região se já tiver as imagens. Use o script de treino para comparar
as divisões. ResNet18, AIC/BIC e seleção de barras são análises complementares.

## Preparo dos dados

| Notebook | Entradas e objetivo |
|---|---|
| [Gerar matrizes por FFT](preparo/gerar_matrizes_fft.ipynb) | Lê as simulações `.mat` com h5py e gera matrizes de harmônicos. |
| [Gerar mapas de calor](preparo/gerar_heatmaps.ipynb) | Lê matrizes `.npy` e gera imagens com NumPy e Matplotlib. Usa scikit-learn para a divisão dos exemplos. |
| [Gerar mapas de calor com ruído](preparo/gerar_heatmaps_com_ruido.ipynb) | Lê o sinal de corrente dos arquivos MATLAB, aplica ruído gaussiano antes da FFT e gera imagens a 30, 45 e 60 dB. Registra a divisão por simulação em um CSV. |
| [Adicionar exemplos sem FAI](preparo/adicionar_nao_fai.ipynb) | Copia mapas de calor sem FAI para a estrutura de imagens do conjunto escolhido. |

## Detecção

| Notebook | Entradas e objetivo |
|---|---|
| [Treinar YOLO em lote](deteccao/treino_yolo_em_lote.ipynb) | Percorre configurações de mapas de calor para treino e avaliação com Ultralytics. |

## Localização

| Notebook | Entradas e objetivo |
|---|---|
| [Experimentos por barra](localizacao/experimentos_por_barra.ipynb) | Gera matrizes e mapas de calor por barra a partir das simulações, treina YOLO e registra resultados. |
| [Variantes de imagem, CNN e AIC/BIC](localizacao/variantes_cnn_aic_bic.ipynb) | Reúne experimentos de geração de imagens, ResNet18 e cálculo dos critérios AIC/BIC. Usa PyTorch, torchvision, OpenCV e scikit-learn. |
| [Comparar divisões em regiões](localizacao/testar_divisoes_em_regioes.ipynb) | Monta datasets por região. Use o [script de treino](../src/train_yolo_cls.py) para treinar e testar cada divisão. |
| [Selecionar barras com Random Forest](localizacao/selecao_barras_random_forest.ipynb) | Extrai características das matrizes NumPy para testar combinações de barras com scikit-learn. |

O notebook de **experimentos por barra** tem uma célula opcional que escreve na planilha Google `Resultados IC` usando `gspread`. Execute essa célula somente após selecionar uma cópia da planilha e
confirmar a aba e os intervalos de destino. Para treinos com YOLO e ResNet18, use um
ambiente do Colab com GPU quando disponível.

## Testes de redução de ruído

O [guia dos testes de redução de ruído](testes_ruido/README.md) reúne os experimentos
com filtros espectrais, U-Net e classificação YOLO em quatro regiões.
