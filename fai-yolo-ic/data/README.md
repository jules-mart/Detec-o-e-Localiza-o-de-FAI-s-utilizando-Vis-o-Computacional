# Dados

Os arquivos usados nas simulações ficam no Google Drive com acesso restrito.
Solicite acesso à equipe do projeto com a conta Google que você usará no Colab.

Depois de obter acesso, monte o Drive no Colab e configure os caminhos de entrada
e saída conforme o [guia dos notebooks](../notebooks/README.md). Para trabalhar com
uma cópia local, use esta estrutura como referência:

```
data/
  mat/          # simulações da rede (.mat), ex.: barra02solo1.mat, barra02solo2.mat ...
  matrizes/     # matrizes geradas pela transformada de Fourier
  imagens/      # heatmaps usados no treino (por modo e escala)
  regioes_4.csv # mapeamento barra -> região (4 regiões), versionado
```

O GitHub contém o mapeamento de barras em `regioes_4.csv`, a
[planilha de resultados](../results/raw/Resultados_IC.xlsx) e os CSVs de
[detecção](../results/deteccao) e [localização](../results/localizacao).
Para regenerar esses CSVs, siga as [instruções do README](../README.md#como-reproduzir-as-tabelas).

TODO: descrever os conjuntos P1 a P3 e C1 e C2 (o que cada um representa na simulação).
