from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar

NORMA = 22.0
BASE_DIR = Path(__file__).resolve().parent
OUT_IMG = BASE_DIR / "greenhouse.png"

# Новый профиль датчиков: утренний провал глубже, пик выше и смещён ближе к 15:00
chasy = [0, 2, 4, 6, 8, 10, 12, 13, 15, 16, 18, 20, 22, 24]
temp = [14.8, 13.6, 12.2, 14.4, 18.9, 23.5, 26.4, 25.8, 27.9, 26.1, 21.3, 18.4, 16.2, 15.0]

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
avg_temp = integral / 24
print(f"средняя температура за день {avg_temp:.2f}")


def raznica(x):
    return f(x) - NORMA


crossings = []
print("\nпересечение нормы:")
for h in range(24):
    if raznica(h) * raznica(h + 1) < 0:
        res = root_scalar(raznica, bracket=[h, h + 1])
        crossings.append(float(res.root))
        print(vremya(res.root))

x = np.linspace(0, 24, 800)
y = f(x)

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(12, 6.8), dpi=160)
fig.patch.set_facecolor("#0b1020")
ax.set_facecolor("#111827")

ax.fill_between(x, y, NORMA, where=(y >= NORMA), interpolate=True, color="#f97316", alpha=0.22, label="выше нормы")
ax.fill_between(x, y, NORMA, where=(y < NORMA), interpolate=True, color="#38bdf8", alpha=0.14, label="ниже нормы")

for i in range(0, len(crossings) - 1, 2):
    ax.axvspan(crossings[i], crossings[i + 1], color="#f59e0b", alpha=0.09)

ax.axhline(NORMA, color="#facc15", linestyle="--", linewidth=1.6, label=f"норма {NORMA:.0f}°C")
ax.axhline(avg_temp, color="#a78bfa", linestyle=":", linewidth=1.5, label=f"средняя {avg_temp:.2f}°C")

ax.plot(x, y, color="#22d3ee", linewidth=6, alpha=0.18)
ax.plot(x, y, color="#22d3ee", linewidth=2.6, label="сплайн температуры")

ax.scatter(chasy, temp, s=38, facecolor="#0b1020", edgecolor="#e2e8f0", linewidth=1.5, zorder=4, label="датчики")
if crossings:
    ax.scatter(
        crossings,
        [NORMA] * len(crossings),
        marker="D",
        s=48,
        color="#facc15",
        edgecolor="#0b1020",
        linewidth=1.0,
        zorder=5,
        label="пересечение нормы",
    )

ax.scatter(res_min.x, t_min, s=110, color="#60a5fa", edgecolor="#ffffff", linewidth=1.2, zorder=6)
ax.scatter(res_max.x, t_max, s=110, color="#fb7185", edgecolor="#ffffff", linewidth=1.2, zorder=6)

ax.annotate(
    f"MIN {t_min:.2f}°C\n{vremya(res_min.x)}",
    xy=(res_min.x, t_min),
    xytext=(res_min.x + 1.4, t_min - 2.3),
    color="#93c5fd",
    fontsize=9.5,
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="#60a5fa", lw=1.4),
    bbox=dict(boxstyle="round,pad=0.3", facecolor="#0f172a", edgecolor="#60a5fa", lw=1),
)
ax.annotate(
    f"MAX {t_max:.2f}°C\n{vremya(res_max.x)}",
    xy=(res_max.x, t_max),
    xytext=(res_max.x + 1.5, t_max + 1.2),
    color="#fda4af",
    fontsize=9.5,
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="#fb7185", lw=1.4),
    bbox=dict(boxstyle="round,pad=0.3", facecolor="#0f172a", edgecolor="#fb7185", lw=1),
)

ax.set_title("Суточный профиль теплицы (кубический сплайн)", fontsize=14, fontweight="bold", pad=14, color="#f8fafc")
ax.set_xlabel("Время суток, ч", fontsize=11, color="#cbd5e1")
ax.set_ylabel("Температура, °C", fontsize=11, color="#cbd5e1")
ax.set_xticks(np.arange(0, 25, 2))
ax.set_xlim(0, 24)
ax.set_ylim(min(temp) - 3.5, max(temp) + 3.2)

ax.grid(True, which="major", linestyle="-", linewidth=0.5, color="#334155", alpha=0.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#475569")
ax.spines["bottom"].set_color("#475569")

ax.legend(loc="upper left", ncol=2, frameon=True, facecolor="#0f172a", edgecolor="#334155", fontsize=8.8)

fig.tight_layout()
fig.savefig(OUT_IMG, dpi=160)
plt.show()