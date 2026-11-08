"""Extrai as abas de results/raw/Resultados_IC.xlsx para CSVs limpos em results/.

Uso (na raiz do repositório):
    python src/00_planilha_para_csv.py [caminho_do_xlsx]

Padroniza nomes (P1-C1, A/B/C/N, Tensao/Corrente), converte textos como
"73.03%" em números e leva tudo para acurácia em % (0-100).
"""
import re
import sys
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

XLSX = Path(sys.argv[1] if len(sys.argv) > 1 else "results/raw/Resultados_IC.xlsx")
OUT = Path("results")
OUT.mkdir(exist_ok=True)
wb = load_workbook(XLSX, data_only=True)
SETS = ["P1-C1", "P1-C2", "P2-C1", "P2-C2", "P3-C1", "P3-C2"]


def num(v):
    """'73.03%', ' 99.34%', '210.64', 0.5 -> float; vazio -> None."""
    if v is None:
        return None
    if isinstance(v, str):
        s = v.strip().replace("%", "").replace(",", ".")
        try:
            return float(s)
        except ValueError:
            return None
    return float(v)


def acc(v):
    """Acurácia em %, aceitando fração (<= 1.0 vira x100)."""
    x = num(v)
    return None if x is None else (x * 100 if x <= 1.0 else x)


def sset(s):
    return re.sub(r"\s*-\s*", "-", s.strip())


def cell(ws, row, col):
    return ws.cell(row=row, column=col).value


def deteccao():
    ws = wb["Página1"]
    rows, treino, cur = [], None, [None] * 4
    for r in ws.iter_rows(min_row=2, values_only=True):
        modo = r[6]
        if modo == "Media Total":
            break
        if modo is None:
            continue
        if r[1]:
            treino = sset(r[1])
        for i in range(4):
            if r[2 + i] is not None:
                cur[i] = r[2 + i]
        grand, fase, tipo, harm = cur
        rows.append({
            "treino": treino,
            "grandeza": grand.replace("ã", "a"),
            "fase": {"FaseA": "A", "FaseB": "B", "FaseC": "C", "Neutro": "N"}[fase.replace(" ", "")],
            "tipo": tipo,
            "harmonicos": int(re.match(r"\d+", harm).group()),
            "modo": modo,
            **{f"teste_{s}": r[7 + i] for i, s in enumerate(SETS)},
            "media": r[13],
            "status": r[14],
            "conjuntos_que_derrubam": r[15],
        })
    df = pd.DataFrame(rows)
    assert len(df) == 504, len(df)
    df.to_csv(OUT / "deteccao_6x6.csv", index=False)
    return df


def ruido():
    ws = wb["Com Ruido"]
    allrows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(allrows) if "SNR_30dB" in r)
    c30 = allrows[h].index("SNR_30dB")
    rows = []
    for r in allrows[h + 1:]:
        lab = r[c30 - 2]
        if lab is None:
            continue
        m = re.match(r"^(P\d - C\d)(?: (\d+)db)?$", lab.strip())
        if not m:
            continue
        rows.append({
            "teste_conjunto": sset(m.group(1)),
            "teste_ruido": f"{m.group(2)}dB" if m.group(2) else "sem_ruido",
            "treino_sem_ruido": acc(r[c30 - 1]),
            "treino_30dB": acc(r[c30]),
            "treino_45dB": acc(r[c30 + 1]),
            "treino_60dB": acc(r[c30 + 2]),
        })
    pd.DataFrame(rows).to_csv(OUT / "ruido.csv", index=False)


def localizacao():
    ws = wb["Localização"]
    # (a) número de regiões x conjunto de teste (P3-C2, corrente fase B, 7 harm, normalizada)
    hdr = [sset(cell(ws, 3, c)) for c in range(5, 11)]
    rows = []
    for r in range(4, 9):
        rows.append({
            "treino": "P3-C2",  # a linha de 33 regiões estava como "P3 - C3" (provável erro)
            "n_regioes": int(re.search(r"\d+", cell(ws, r, 3)).group()),
            **{f"teste_{h}": num(cell(ws, r, 5 + i)) for i, h in enumerate(hdr)},
        })
    pd.DataFrame(rows).to_csv(OUT / "localizacao_n_regioes.csv", index=False)

    # (b) YOLO 4 regiões por barra de medição (corrente fase B, 5 harmônicos 12-16)
    rows = []
    for r in range(11, 41):
        b = cell(ws, r, 2)
        if b is None:
            continue
        rows.append({
            "barra": b,
            "medida": "div" if b.endswith("div") else ("subestacao" if b == "MSub" else "bruta"),
            "acc_normalizada": num(cell(ws, r, 3)),
            "acc_log": num(cell(ws, r, 4)),
            "aic": num(cell(ws, r, 5)),
            "bic": num(cell(ws, r, 6)),
        })
    pd.DataFrame(rows).to_csv(OUT / "localizacao_yolo_por_barra.csv", index=False)

    # (c) harmônicas múltiplas de 3 (3, 6, 9, 12, 15), 4 regiões
    rows = [{"barra": cell(ws, r, 2), "acc_normalizada": num(cell(ws, r, 3)),
             "acc_log": num(cell(ws, r, 4))} for r in range(44, 49)]
    pd.DataFrame(rows).to_csv(OUT / "localizacao_harmonicas_mult3.csv", index=False)

    # (d) CNN vs YOLO por sinal (treino P3-C2)
    rows = []
    for r in range(52, 62):
        rows.append({
            "treino": "P3-C2",
            "sinal": cell(ws, r, 2),
            "cnn_normalizada": acc(cell(ws, r, 5)),
            "cnn_log": acc(cell(ws, r, 6)),
            "yolo_4regioes": acc(cell(ws, r, 7)),
            "yolo_aic": num(cell(ws, r, 8)),
            "yolo_bic": num(cell(ws, r, 9)),
            "yolo_5regioes": acc(cell(ws, r, 10)),
            "yolo_6regioes": acc(cell(ws, r, 11)),
        })
    pd.DataFrame(rows).to_csv(OUT / "localizacao_cnn_vs_yolo.csv", index=False)

    # (e) matriz 4 regiões, corrente fases C e A, 100 harmônicos, normalizada
    rows = []
    hdr = [sset(cell(ws, 12, c)) for c in range(16, 22)]
    for first in (4, 13):
        for r in range(first, first + 6):
            rows.append({
                "treino": sset(cell(ws, r, 12)),
                "sinal": cell(ws, r, 13),
                **{f"teste_{h}": num(cell(ws, r, 16 + i)) for i, h in enumerate(hdr)},
            })
    pd.DataFrame(rows).to_csv(OUT / "localizacao_4regioes_matriz.csv", index=False)

    # (f) modos de imagem x AIC/BIC (ResNet18, harmônicos 12-49)
    rows = []
    for r in range(25, 69):
        if cell(ws, r, 12) is None:
            continue
        rows.append({
            "modo_imagem": cell(ws, r, 12),
            "escala": cell(ws, r, 13),
            "k_harmonicos": int(num(cell(ws, r, 14))),
            "menor_loss_treino": num(cell(ws, r, 15)),
            "aic": num(cell(ws, r, 16)),
            "bic": num(cell(ws, r, 17)),
        })
    pd.DataFrame(rows).sort_values("aic").to_csv(OUT / "modos_imagem_aic_bic.csv", index=False)


if __name__ == "__main__":
    deteccao()
    ruido()
    localizacao()
    print("CSVs gerados em", OUT.resolve())
