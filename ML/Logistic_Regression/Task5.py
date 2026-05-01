import numpy as np

# Base class for gradient descent models
class BaseGD:
    def __init__(self, lr=0.05, epochs=1000):
        self.lr = lr
        self.epochs = epochs
        self.beta = None

    def predict(self, X):
        raise NotImplementedError("Use child class implementation")

# Linear Regression using Gradient Descent
class LinearRegressionGD(BaseGD):
    def fit(self, X, Y):
        n, m = X.shape
        self.beta = np.random.randn(m, 1)   # random start
        for _ in range(self.epochs):
            preds = X @ self.beta
            grad = (X.T @ (preds - Y)) / n
            self.beta -= self.lr * grad
        return self

    def predict(self, X):
        return X @ self.beta

# Logistic Regression using Gradient Descent
class LogisticRegressionGD(BaseGD):
    def __init__(self, lr=0.05, epochs=1000):
        super().__init__(lr, epochs)

    def _sigmoid(self, z):
        return 1 / (1 + np.exp(-z))

    def fit(self, X, Y):
        n, m = X.shape
        self.beta = np.random.randn(m, 1)
        for _ in range(self.epochs):
            p = self._sigmoid(X @ self.beta)
            grad = (X.T @ (p - Y)) / n
            self.beta -= self.lr * grad
        return self

    def predict(self, X):
        return (self._sigmoid(X @ self.beta) > 0.5).astype(int)
