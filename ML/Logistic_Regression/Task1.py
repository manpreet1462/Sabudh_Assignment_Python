import numpy as np

def generate_dataset(theta, n, m, seed=None):
    """
    Create a binary dataset for logistic regression.
    theta : probability of flipping each label (noise)
    n     : number of rows
    m     : number of features (excluding bias)
    """
    if seed is not None:
        np.random.seed(seed)

    beta = np.random.randn(m + 1)           # true coefficients
    X = np.random.randn(n, m)               # features
    X = np.hstack([np.ones((n, 1)), X])     # add bias column

    z = X @ beta
    p = 1 / (1 + np.exp(-z))                # logistic function
    Y = (p > 0.5).astype(int).reshape(-1, 1)

    flips = (np.random.rand(n, 1) < theta).astype(int)  # add noise
    Y = np.abs(Y - flips)

    return X, Y, beta
