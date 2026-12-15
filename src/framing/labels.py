import numpy as np

# Single source of truth for the 14 frame labels and their column order.
# TODO: check the exact spellings against the official data/scorer before first use.
FRAMES = [
    "Economic",
    "Capacity_and_resources",
    "Morality",
    "Fairness_and_equality",
    "Legality_Constitutionality_and_jurisprudence",
    "Policy_prescription_and_evaluation",
    "Crime_and_punishment",
    "Security_and_defense",
    "Health_and_safety",
    "Quality_of_life",
    "Cultural_identity",
    "Public_opinion",
    "Political",
    "External_regulation_and_reputation",
]
FRAME2ID = {f: i for i, f in enumerate(FRAMES)}


def encode(labels: list[str]) -> np.ndarray:
    # ["Economic", "Political"] -> multi-hot vector of length 14; unknown names raise KeyError
    vec = np.zeros(len(FRAMES), dtype=np.float32)
    for name in labels:
        vec[FRAME2ID[name]] = 1.0
    return vec


def decode(vec) -> list[str]:
    # multi-hot (0/1) vector -> label names in FRAMES order; empty list = "None"
    return [FRAMES[i] for i, v in enumerate(vec) if v >= 0.5]
