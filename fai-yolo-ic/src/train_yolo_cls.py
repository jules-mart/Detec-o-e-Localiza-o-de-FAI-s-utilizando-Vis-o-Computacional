"""Treino/avaliação do YOLO em modo classificação (localização por região).

Parâmetros iniciais baseados no que foi usado na IC (confira com o notebook do Colab):
modelo yolo26m-cls.pt, 10 épocas, imgsz 320, batch 16, um treino por barra de medição
e por modo de imagem (Normalizada, Log).

Uso:
    python src/train_yolo_cls.py --data data/imagens/M26div_Normalizada --name M26div_Normalizada

A pasta --data deve ter train/ val/ (e test/) com uma subpasta por região (1 a 4).
"""
import argparse

from ultralytics import YOLO


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--model", default="yolo26m-cls.pt")
    ap.add_argument("--epochs", type=int, default=10)
    ap.add_argument("--imgsz", type=int, default=320)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--project", default="runs/Localizacao_testes")
    a = ap.parse_args()

    model = YOLO(a.model)
    model.train(data=a.data, epochs=a.epochs, imgsz=a.imgsz, batch=a.batch,
                project=a.project, name=a.name)
    metrics = model.val(data=a.data, split="test")
    print(f"{a.name}: acurácia top-1 (teste) = {metrics.top1:.4f}")


if __name__ == "__main__":
    main()
