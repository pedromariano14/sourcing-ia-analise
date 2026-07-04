"""Carga e preparação da base de sourcing/recrutamento."""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "mock_sourcing_dataset.csv"

DATE_COLS = [
    "sourced_date",
    "first_contact_date",
    "screening_date",
    "interview1_date",
    "test_date",
    "offer_date",
    "hired_date",
]

# Ordem real do funil, obtida a partir da sequência temporal das datas de cada etapa
FUNNEL_STAGES = [
    "sourced",
    "responded",
    "screened",
    "interviewed",
    "tested",
    "offered",
    "hired",
]

STAGE_FLAG_COL = {
    "sourced": None,
    "responded": "response_received",
    "screened": "screening_pass",
    "interviewed": "interview1_pass",
    "tested": "test_taken",
    "offered": "offer_sent",
    "hired": "hired",
}


def load_raw(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=DATE_COLS)
    return df


def add_funnel_features(df: pd.DataFrame) -> pd.DataFrame:
    """Adiciona colunas derivadas usadas em toda a análise:

    - stage_reached: última etapa do funil que o candidato efetivamente alcançou
    - stage_reached_idx: posição ordinal dessa etapa (0=sourced ... 6=hired)
    - is_ghosted: candidato nunca respondeu ao contato (final_stage == 'Rejected' e sem resposta)
    - is_stalled: candidato segue em uma etapa intermediária sem decisão/motivo de rejeição registrado
      (nem contratado, nem explicitamente rejeitado) — é o público de "vale a pena insistir?"
    """
    df = df.copy()

    flags = [
        "response_received",
        "screening_pass",
        "interview1_pass",
        "test_taken",
        "offer_sent",
        "hired",
    ]
    stage_idx = pd.Series(0, index=df.index)
    for i, flag in enumerate(flags, start=1):
        stage_idx = stage_idx.where(~df[flag].astype(bool), i)
    df["stage_reached_idx"] = stage_idx
    df["stage_reached"] = df["stage_reached_idx"].map(dict(enumerate(FUNNEL_STAGES)))

    df["is_ghosted"] = ~df["response_received"]

    active_no_decision_stages = ["Screening", "Interview", "Test", "Offer"]
    df["is_stalled"] = df["final_stage"].isin(active_no_decision_stages) & df["rejection_reason"].isna()

    return df


def load_dataset(path: Path = DATA_PATH) -> pd.DataFrame:
    return add_funnel_features(load_raw(path))
