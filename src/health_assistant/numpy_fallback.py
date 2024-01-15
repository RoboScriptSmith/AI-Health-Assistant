"""Pure-NumPy regularized logistic risk estimator fallback."""

import numpy as np


class NumpyLogisticClassifier:
    """Binary classifier fitted via L2-regularized gradient descent on standardized features."""

    def __init__(self, lr: float = 0.25, epochs: int = 400, l2: float = 0.02):
        self.lr = lr
        self.epochs = epochs
        self.l2 = l2
        self.mean_: np.ndarray | None = None
        self.std_: np.ndarray | None = None
        self.weights_: np.ndarray | None = None
        self.bias_: float = 0.0


    @staticmethod
    def _sigmoid(z: np.ndarray) -> np.ndarray:
        clipped = np.clip(z, -35.0, 35.0)
        return 1.0 / (1.0 + np.exp(-clipped))

    def _standardize(self, X: np.ndarray) -> np.ndarray:
        z = (X - self.mean_) / self.std_
        return np.clip(z, -6.0, 6.0)
