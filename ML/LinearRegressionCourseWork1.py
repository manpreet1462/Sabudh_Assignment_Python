import numpy as np

def generate_dataset(sigma, n, m):
    """
    Generate a dataset of n samples with m features + 1 bias term
    yi = xi * beta + e
    """
    X = np.random.randn(n, m)  # n x m
    X = np.hstack((np.ones((n, 1)), X))  # Now X is n x (m+1)

    beta = np.random.randn(m + 1, 1)  # (m+1) x 1 random coefficients
    e = np.random.normal(0, sigma, size=(n, 1))  # Gaussian noise

    Y = X.dot(beta) + e  # Y = Xβ + e

    return X, Y, beta


def linear_regression_gradient_descent(X, Y, k, tau, lmbda):
    """
    Linear Regression using Gradient Descent
    """
    n, m = X.shape  # n samples, m features (m includes bias column)
    beta = np.random.randn(m, 1)
    prev_cost = float('inf')

    for i in range(k):
        Y_pred = X.dot(beta)
        error = Y_pred - Y
        cost = (1 / (2*n)) * np.sum(error ** 2)  # MSE cost

        if abs(prev_cost - cost) < tau:
            break

        gradient = (1 / n) * X.T.dot(error)  # Gradient of cost function
        beta = beta - lmbda * gradient 
        prev_cost = cost

    return beta, cost

X, Y, true_beta = generate_dataset(sigma=0.1, n=100, m=2)
learned_beta, cost = linear_regression_gradient_descent(X, Y, k=1000, tau=0.0001, lmbda=0.01)
print("True Beta:", true_beta.T)
print("Learned Beta:", learned_beta.T)
print("Cost:", cost)





"""
Report: Effect of dataset size (n) and noise (sigma) on learning beta

Objective:
This experiment is to see how changing the number of samples (n) and the amount of noise (sigma) affects how well gradient descent
can learn the actual beta values used to generate the output Y.

Setup:
- We used 3 features (m = 3).
- Gradient descent was run with:
  - learning rate (lambda) = 0.01
  - max iterations (k) = 1000
  - convergence threshold (tau) = 1e-4

What we did:
We generated different datasets by changing the values of n (like 20, 100, 1000) and sigma (like 0.1 and 1.0). 
Then we used our gradient descent function to learn the beta values. We compared the learned beta values with the original ones used to generate Y.

What we observed:
- When n was small (like 20), the learned beta was not very close to the true beta, especially when sigma was large.
- When n was large (like 1000), the learned beta was much closer to the true beta, even if there was more noise.
- Higher noise (sigma) made learning more difficult, but having more data helped reduce that effect.

Conclusion:
- Larger datasets help the model learn better.
- Higher noise makes learning harder.
- Gradient descent works well if there is either less noise or more data to work with.
"""
