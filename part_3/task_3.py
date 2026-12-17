import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad

NORMA = 22

chasy = [0, 2, 3, 5, 7, 9, 10, 13, 15, 16, 18, 20, 22, 24]
temp = [16.2, 15.4, 15.1, 15.3, 17.0, 20.1, 21.8, 26.3, 26.8, 25.9, 22.9, 19.6, 17.5, 16.0]

f = CubicSpline(chasy, temp)


def minus_f(x):
    return -f(x)


def vremya(x):
    h = int(x)
    m = int((x - h) * 60)
    return f"{h:02d}:{m:02d}"


vse_chasy = np.arange(0, 25)
print("температура по часам:")
for h in vse_chasy:
    print(f"{h:02d}:00 - {float(f(h)):.1f}")

h_min = vse_chasy[np.argmin(f(vse_chasy))]
h_max = vse_chasy[np.argmax(f(vse_chasy))]

res_min = minimize_scalar(f, bounds=(max(h_min - 1, 0), min(h_min + 1, 24)), method="bounded")
res_max = minimize_scalar(minus_f, bounds=(max(h_max - 1, 0), min(h_max + 1, 24)), method="bounded")

t_min = float(f(res_min.x))
t_max = float(f(res_max.x))
print(f"\nминимум {t_min:.2f} в {vremya(res_min.x)}")
print(f"максимум {t_max:.2f} в {vremya(res_max.x)}")

integral, pogreshnost = quad(f, 0, 24)
print(f"средняя температура за день {integral / 24:.2f}")


def raznica(x):
    return f(x) - NORMA


print("\nпересечение нормы:")
for h in range(24):
    if raznica(h) * raznica(h + 1) < 0:
        res = root_scalar(raznica, bracket=[h, h + 1])
        print(vremya(res.root))

x = np.linspace(0, 24, 500)

plt.figure(figsize=(10, 6))
plt.plot(x, f(x), label="кривая температуры")
plt.scatter(chasy, temp, color="black", label="данные датчика")
plt.scatter(res_min.x, t_min, color="blue", s=100, label="минимум")
plt.scatter(res_max.x, t_max, color="red", s=100, label="максимум")
plt.axhline(NORMA, color="green", linestyle="--", label="норма 22")
plt.title("Температура в теплице за сутки")
plt.xlabel("час")
plt.ylabel("температура")
plt.legend()
plt.grid()
plt.savefig("greenhouse.png")
plt.show()
