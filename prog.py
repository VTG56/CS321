import numpy as np
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data[:,2]
Y = iris.target

mask = (Y==0)|(Y==1)
X = X[mask]
Y = Y[mask]

w = 0.1
b = 0.1
alpha = 0.01

def sigmoid(z):
    return 1/(1+np.exp(-z))

for i in range(1000):
    for j in range(len(X)):

        x = X[j]
        y = Y[j]
        
        z = w*x + b
        a = sigmoid(z)
        
        dw = x*(a-y)
        db = a-y
        
        w = w - alpha*dw
        b = b - alpha*db
val = float(input("enter petal length: "))
prob = sigmoid(w*val+b)

if prob>=0.5:
    print("versicolor")
else:
    print("setosa")

plt.scatter(X,Y,c=Y)
x_line = np.linspace(min(X), max(X), 100)
y_line = sigmoid(w*x_line + b)

plt.plot(x_line, y_line)
plt.xlabel("petal length")
plt.ylabel("Probability")
plt.show()