import random

import numpy as np
import torch


def get_device() -> torch.device:
    # cuda (Colab/Kaggle) > mps (Mac) > cpu
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
