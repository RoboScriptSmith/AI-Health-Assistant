"""Pure-NumPy regularized logistic risk estimator fallback."""

import numpy as np


class NumpyLogisticClassifier:
    """Binary classifier fitted via L2-regularized gradient descent on standardized features."""

    def __init__(self, lr: float = 0.25, epochs: int = 400, l2: float = 0.015):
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


    def fit(self, X: np.ndarray, y: np.ndarray) -> "NumpyLogisticClassifier":
        X_arr = np.asarray(X, dtype=np.float64)
        y_arr = np.asarray(y, dtype=np.float64)
        self.mean_ = np.mean(X_arr, axis=0)
        raw_std = np.std(X_arr, axis=0)
        self.std_ = np.where(raw_std < 1e-6, 1.0, raw_std)

        X_scaled = self._standardize(X_arr)
        n_samples, n_features = X_scaled.shape
        self.weights_ = np.zeros(n_features, dtype=np.float64)
        self.bias_ = 0.0

        for _ in range(self.epochs):
            logits = X_scaled @ self.weights_ + self.bias_
            preds = self._sigmoid(logits)
            err = preds - y_arr
            grad_w = (X_scaled.T @ err) / n_samples + self.l2 * self.weights_
            grad_b = float(np.mean(err))
            self.weights_ -= self.lr * grad_w
            self.bias_ -= self.lr * grad_b
        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        X_scaled = self._standardize(np.asarray(X, dtype=np.float64))
        pos = self._sigmoid(X_scaled @ self.weights_ + self.bias_)
        return np.column_stack([1.0 - pos, pos])

    def predict(self, X: np.ndarray) -> np.ndarray:
        probs = self.predict_proba(X)[:, 1]
        return (probs >= 0.5).astype(np.int64)
