# Testes de redução de ruído

[Redução de ruído com filtros, U-Net e YOLO](reducao_ruido_ia_yolo.ipynb) avalia a
localização de faltas em quatro regiões a 30, 45 e 60 dB. O exemplo usa P3-C2 e
corrente da fase B. Ele compara Spectral Gating, Wiener direcional com SVD e uma
U-Net treinada para reconstruir o heatmap limpo. O YOLO avalia a localização em
cada nível de ruído e também testa a transferência do treino limpo para casos ruidosos.

Para executar, abra o notebook no Colab com GPU, monte o Drive e ajuste
`DRIVE_IC` e `CAMINHO_MAT` de acordo com o [guia dos dados](../../data/README.md).
O notebook gera os dados intermediários em `/content` e grava pesos, figuras e
resumos no diretório `RESULT_DRIVE` quando as etapas correspondentes são executadas.

Se a criação do cache falhar porque os sinais têm comprimentos diferentes, a
célula seguinte usa os sinais carregados para padronizar o comprimento por recorte
ou preenchimento por reflexão. Registre esse preenchimento ao comparar o experimento
com outros protocolos.

O benchmark do YOLO compara os três tratamentos. Para medir o ganho de cada um
sobre casos ruidosos sem tratamento, inclua esse controle com a mesma escala de
cores e os mesmos casos de teste.
