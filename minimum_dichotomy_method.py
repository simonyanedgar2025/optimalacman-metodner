import math
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

def f(x):
    return math.cos(x) - 0.3 * x

left, right = 1.0, 5.0
eps = 0.5
delta = 0.125

left_history = []
right_history = []

while right - left > eps:
    mid = (left + right) / 2
    x1 = mid - delta / 2
    x2 = mid + delta / 2

    if f(x1) <= f(x2):
        right = x2
    else:
        left = x1

    left_history.append(left)
    right_history.append(right)

print("left:", left_history)
print("right:", right_history)

x = sp.Symbol('x', real=True)
derivative = sp.diff(sp.cos(x) - sp.Float(0.3) * x, x)
exact_point = float(sp.nsolve(derivative, 3.5))

print("exact minimum x =", exact_point)
print("approx minimum x =", (left + right) / 2)

xx = np.linspace(1, 5, 300)
yy = np.cos(xx) - 0.3 * xx

plt.plot(xx, yy)
plt.scatter(exact_point, f(exact_point), color="red")
plt.grid(True)
plt.show()
