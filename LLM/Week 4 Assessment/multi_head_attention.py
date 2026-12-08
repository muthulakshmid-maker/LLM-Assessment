import numpy as np

words = np.array(
    [
        [1.0, 0.0, 1.0, 0.0],
        [0.0, 1.0, 0.0, 1.0],
        [1.0, 1.0, 0.0, 0.0],
    ]
)

head1 = words[:, :2]
head2 = words[:, 2:]


def attention(head):
    scores = head @ head.T
    scores = scores / np.sqrt(head.shape[1])

    exp_scores = np.exp(scores)
    weights = exp_scores / exp_scores.sum(axis=1, keepdims=True)

    return weights @ head


output1 = attention(head1)
output2 = attention(head2)

combined_output = np.concatenate([output1, output2], axis=1)

print("Head 1 output:")
print(output1)

print("\nHead 2 output:")
print(output2)

print("\nCombined output:")
print(combined_output)
