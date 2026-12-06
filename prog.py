import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

def knn(X_train, y_train, test, k):
    distances = []

    for i in range(len(X_train)):
        d = np.sqrt(np.sum((test - X_train[i])**2))
        distances.append((d, y_train[i]))
    distances.sort()
    neighbors = distances[:k]

    votes = {}

    for d,label in neighbors:
        votes[label] = votes.get(label,0)+1
    return max(votes, key=votes.get)

predictions = []
for test in X_test:
    predictions.append(knn(X_train, y_train, test, 3))

accuracy = np.mean(np.array(predictions)==y_test)
print("Accuracy of test dataset:", accuracy)

sample = list(map(float, input("Enter 4 features: ").split()))
pred = knn(X_train, y_train, np.array(sample), 3)

print("Predicted class:", iris.target_names[pred])