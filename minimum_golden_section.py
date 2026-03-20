import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return math.cos(x) - 0.3 * x

a = 1.0
b = 5.0
eps = 0.5

phi = (math.sqrt(5) - 1) / 2

left = a
right = b

x1 = right - phi * (right - left)
x2 = left + phi * (right - left)

a_list = []
b_list = []

while right - left > eps:
    if f(x1) < f(x2):
        right = x2
        x2 = x1
        x1 = right - phi * (right - left)
    else:
        left = x1
        x1 = x2
        x2 = left + phi * (right - left)

    a_list.append(left)
    b_list.append(right)

print("a:", a_list)
print("b:", b_list)

xmin = (left + right) / 2
ymin = f(xmin)

print("xmin =", xmin)
print("f(xmin) =", ymin)

xs = np.linspace(a, b, 300)
ys = np.cos(xs) - 0.3 * xs

plt.plot(xs, ys)
plt.scatter(xmin, ymin, color="red")
plt.grid(True)
plt.show()
