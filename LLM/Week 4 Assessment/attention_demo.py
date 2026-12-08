import numpy as np

words = np.array(
    [
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0],
    ]
)

Q = words
K = words
V = words

scores = Q @ K.T

scores = scores / np.sqrt(K.shape[1])

exp_scores = np.exp(scores)
attention_weights = exp_scores / exp_scores.sum(axis=1, keepdims=True)

output = attention_weights @ V

print("Attention weights:")
print(attention_weights)

print("\nAttention output:")
print(output)
