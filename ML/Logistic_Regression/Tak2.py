import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def log_loss(X, Y, beta, eps=1e-10):
    n = X.shape[0]
    p = np.clip(sigmoid(X @ beta), eps, 1 - eps)
    return (-1.0 / n) * (Y.T @ np.log(p) + (1 - Y).T @ np.log(1 - p))

def train_logistic_gd(X, Y, k, tau, lr, seed=None):
    if seed is not None:
        np.random.seed(seed)

    n, m = X.shape
    beta = np.random.randn(m, 1)
    prev = np.inf

    for _ in range(k):
        p = sigmoid(X @ beta)
        grad = (X.T @ (p - Y)) / n
        beta -= lr * grad

        loss = float(log_loss(X, Y, beta))
        if abs(prev - loss) < tau:   # stop if loss change small
            break
        prev = loss

    return beta, loss
