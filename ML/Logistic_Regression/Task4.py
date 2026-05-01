import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def log_loss_reg(X, Y, beta, lam=0.0, reg='none', eps=1e-10):
    n = X.shape[0]
    p = np.clip(sigmoid(X @ beta), eps, 1 - eps)
    base = (-1.0 / n) * (Y.T @ np.log(p) + (1 - Y).T @ np.log(1 - p))
    w = beta[1:, :]   # skip bias
    if reg == 'l2':
        return base + (lam / (2*n)) * (w.T @ w)
    if reg == 'l1':
        return base + (lam / n) * np.sum(np.abs(w))
    return base

def train_logistic_reg(X, Y, k=1500, lr=0.1, lam=0.0, reg='none'):
    n, m = X.shape
    beta = np.random.randn(m, 1)

    for _ in range(k):
        p = sigmoid(X @ beta)
        grad = (X.T @ (p - Y)) / n

        if reg == 'l2':
            grad[1:, :] += (lam / n) * beta[1:, :]
        elif reg == 'l1':
            grad[1:, :] += (lam / n) * np.sign(beta[1:, :])

        beta -= lr * grad

    return beta
