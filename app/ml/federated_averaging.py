from typing import Iterable, Sequence

import numpy as np


def federated_average_weights(weight_batches: Sequence[Iterable[float]]):
    filtered = [np.array(batch) for batch in weight_batches if batch]
    if not filtered:
        return None
    stacked = np.stack(filtered)
    averaged = np.mean(stacked, axis=0)
    return averaged.tolist()
