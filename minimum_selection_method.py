import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t', real=True)
expr = sp.cos(t) - sp.Float(0.3) * t

a, b = 1, 5
eps = 0.5
n = 8

grid_x = [a + i * (b - a) / n for i in range(n + 1)]
grid_y = [float(expr.subs(t, point)) for point in grid_x]

exact_x = float(sp.nsolve(sp.diff(expr, t), 3.5))
exact_y = float(expr.subs(t, exact_x))

best_index = grid_y.index(min(grid_y))
approx_x = grid_x[best_index]
approx_y = grid_y[best_index]

error = abs(exact_x - approx_x)

if error <= eps:
    print("loss =", error)
else:
    print("shexumy shat a")

curve_x = np.linspace(a, b, 300)
curve_y = np.cos(curve_x) - 0.3 * curve_x

plt.plot(curve_x, curve_y)
plt.scatter(exact_x, exact_y, color="red")
plt.grid(True)
plt.show()
