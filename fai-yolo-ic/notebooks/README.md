# Notebooks dos experimentos de FAI

Os notebooks foram exportados do Google Colab. Os caminhos de entrada e saída refletem
a organização do Drive usada em cada experimento. Antes de executar, monte o Drive no
Colab e ajuste os caminhos em `/content/drive/MyDrive/` para as pastas da sua cópia.
Consulte a [estrutura dos dados](../data/README.md) para localizar as simulações e o
mapeamento de barras.

## Preparo dos dados

| Notebook | Entradas e objetivo |
|---|---|
| [Gerar matrizes por FFT](preparo/gerar_matrizes_fft.ipynb) | Lê as simulações `.mat` com h5py e gera matrizes de harmônicos. |
| [Gerar mapas de calor](preparo/gerar_heatmaps.ipynb) | Lê matrizes `.npy` e gera imagens com NumPy e Matplotlib. Usa scikit-learn para a divisão dos exemplos. |
| [Adicionar exemplos sem FAI](preparo/adicionar_nao_fai.ipynb) | Copia mapas de calor sem FAI para a estrutura de imagens do conjunto escolhido. |

## Detecção

| Notebook | Entradas e objetivo |
|---|---|
| [Treinar e avaliar YOLO](deteccao/treino_yolo.ipynb) | Usa mapas de calor organizados por classe e permite avaliar pesos treinados em outro conjunto. |
| [Treinar YOLO em lote](deteccao/treino_yolo_em_lote.ipynb) | Percorre configurações de mapas de calor para treino e avaliação com Ultralytics. |

## Localização

| Notebook | Entradas e objetivo |
|---|---|
| [Experimentos por barra](localizacao/experimentos_por_barra.ipynb) | Gera matrizes e mapas de calor por barra a partir das simulações, treina YOLO e registra resultados. |
| [Variantes de imagem, CNN e AIC/BIC](localizacao/variantes_cnn_aic_bic.ipynb) | Reúne experimentos de geração de imagens, ResNet18 e cálculo dos critérios AIC/BIC. Usa PyTorch, torchvision, OpenCV e scikit-learn. |
| [Comparar divisões em regiões](localizacao/testar_divisoes_em_regioes.ipynb) | Copia as imagens para divisões por região e treina e avalia classificadores YOLO. |
| [YOLO com quatro regiões](localizacao/yolo_quatro_regioes.ipynb) | Organiza as classes regionais, treina YOLO e avalia os conjuntos da planilha. |
| [Avaliar modelos YOLO](localizacao/avaliar_modelos_yolo.ipynb) | Usa pesos `best.pt` e imagens já divididas por região para avaliar vários conjuntos. |
| [Selecionar barras com Random Forest](localizacao/selecao_barras_random_forest.ipynb) | Usa tabelas de características geradas em etapas anteriores para testar combinações de barras com scikit-learn. |

Os notebooks de **experimentos por barra**, **YOLO com quatro regiões** e **avaliação
de modelos YOLO** têm células que escrevem na planilha Google `Resultados IC` usando
`gspread`. Execute essas células somente após selecionar uma cópia da planilha e
confirmar a aba e os intervalos de destino. Para treinos com YOLO e ResNet18, use um
ambiente do Colab com GPU quando disponível.
