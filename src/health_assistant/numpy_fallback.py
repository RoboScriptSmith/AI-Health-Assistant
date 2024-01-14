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
