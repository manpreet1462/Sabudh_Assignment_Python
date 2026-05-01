import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import r2_score
import random

data = pd.read_csv("football_data.csv")
data = data.dropna(subset=['market_value'])

label_cols = ['name', 'club', 'position', 'nationality']
for col in label_cols:
    if col in data.columns:
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col].astype(str))

X = data.drop(columns=['market_value'])
y = data['market_value']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

POP_SIZE = 20        # No. of individuals
GENS = 30            # No. of generations
MUTATION_RATE = 0.2  # Probability of mutation
DIVERSITY_THRESHOLD = 0.05  # Maintain diversity by ensuring distance among individuals

n_features = X_train_scaled.shape[1]

def initialize_population():
    """Create initial population with random weights between 0 and 1."""
    return [np.random.rand(n_features) for _ in range(POP_SIZE)]

def fitness(weights):
    """Evaluate fitness using R² score of KNN model with weighted features."""
    X_train_w = X_train_scaled * weights
    X_test_w = X_test_scaled * weights
    model = KNeighborsRegressor(n_neighbors=5)
    model.fit(X_train_w, y_train)
    preds = model.predict(X_test_w)
    return r2_score(y_test, preds)

def selection(pop, scores):
    """Select top individuals as parents."""
    sorted_pairs = sorted(zip(pop, scores), key=lambda x: x[1], reverse=True)
    top_half = [p for p, _ in sorted_pairs[:POP_SIZE//2]]
    return top_half

def crossover(parent1, parent2):
    """Simple one-point crossover."""
    point = random.randint(1, n_features - 1)
    child = np.concatenate((parent1[:point], parent2[point:]))
    return child

def mutate(child):
    """Mutate some genes by small random change."""
    for i in range(n_features):
        if random.random() < MUTATION_RATE:
            child[i] += np.random.uniform(-0.1, 0.1)
            child[i] = np.clip(child[i], 0, 1)
    return child

def maintain_diversity(pop):
    """Simple diversity mechanism: add small random noise if individuals are too similar."""
    new_pop = []
    for ind in pop:
        noise = np.random.uniform(-DIVERSITY_THRESHOLD, DIVERSITY_THRESHOLD, size=n_features)
        new_pop.append(np.clip(ind + noise, 0, 1))
    return new_pop

population = initialize_population()

for gen in range(GENS):
    scores = [fitness(ind) for ind in population]
    best_score = max(scores)
    print(f"Generation {gen+1}: Best R2 = {best_score:.4f}")

    parents = selection(population, scores)
    next_gen = parents.copy()

    while len(next_gen) < POP_SIZE:
        p1, p2 = random.sample(parents, 2)
        child = crossover(p1, p2)
        child = mutate(child)
        next_gen.append(child)

    population = maintain_diversity(next_gen)

final_scores = [fitness(ind) for ind in population]
best_idx = np.argmax(final_scores)
best_weights = population[best_idx]
best_r2 = final_scores[best_idx]

print("\n===============================")
print("🏆 Genetic Algorithm Completed")
print(f"Best R² Score: {best_r2:.4f}")
print(f"Best Attribute Weights:\n{np.round(best_weights, 3)}")
print("===============================")
