"""
Derivative Explanation:
The logistic regression model predicts p = sigmoid(Xβ).
The cost function is:
    J(β) = -(1/n) Σ [ y log(p) + (1 - y) log(1 - p) ]
When we take the derivative with respect to β, we get:
    dJ/dβ = (1/n) * X^T (p - y)
This is the gradient used in gradient descent.

Effect of n (dataset size):
- When n is small, the model does not have enough examples, so it may not learn the true pattern well.
- When n is large, the model gets more information from the data and the estimated coefficients are closer to the true values.

Effect of θ (noise level):
- When θ is small, labels are mostly correct, so the model can learn accurately.
- When θ increases, more labels are flipped randomly. This makes learning harder because the data contains mistakes, and the model coefficients move away from the true values.
- Very high θ means the dataset becomes almost random, and logistic regression cannot find meaningful patterns.
"""
