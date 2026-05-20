from typing import Iterable, Sequence


class LSTMModel:
    def __init__(self, input_shape=(50, 1), units=64):
        self.input_shape = input_shape
        self.units = units

    def build(self):
        return {"architecture": "lstm", "input_shape": self.input_shape, "units": self.units}

    def train(self, samples: Sequence[Iterable[float]]):
        return {"trained_samples": len(samples) if samples else 0}
