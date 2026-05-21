import numpy as np
import time
from numba import njit


def energy_load(x):
    return 100 + 30 * np.sin(x) + 10 * np.cos(2 * x)


def monte_carlo_python(iterations):
    total = 0

    for _ in range(iterations):
        x = np.random.uniform(0, np.pi)
        value = 100 + 30 * np.sin(x) + 10 * np.cos(2 * x)
        total += value

    integral = np.pi * total / iterations
    return integral


@njit
def monte_carlo_numba(iterations):
    total = 0.0

    for _ in range(iterations):
        x = np.random.random() * np.pi
        value = 100 + 30 * np.sin(x) + 10 * np.cos(2 * x)
        total += value

    integral = np.pi * total / iterations
    return integral


x_values = np.linspace(0, np.pi, 100000)
true_value = np.trapezoid(energy_load(x_values), x_values)

iterations_list = [1000, 10000, 100000, 500000]

monte_carlo_numba(10)

print("Точне значення інтеграла:", true_value)
print()

for iterations in iterations_list:
    start = time.time()
    result_python = monte_carlo_python(iterations)
    time_python = time.time() - start

    error_python = abs(true_value - result_python)

    start = time.time()
    result_numba = monte_carlo_numba(iterations)
    time_numba = time.time() - start

    error_numba = abs(true_value - result_numba)

    print("Кількість ітерацій:", iterations)

    print("Python результат:", result_python)
    print("Python похибка:", error_python)
    print("Python час:", time_python)

    print("Numba результат:", result_numba)
    print("Numba похибка:", error_numba)
    print("Numba час:", time_numba)

    print("-" * 40)