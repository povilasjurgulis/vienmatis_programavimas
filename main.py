# Vienmatis optimizavimas - 1 Optimizavimo Metodų užduotis
import dalijimo_pusiau, auksinis_pjuvis, niutono, matplotlib.pyplot as plt, numpy as np

# Tikslo funkcija (mano a=3, o b=4)
def f(x):
    return (x**2 - 3)**2/4-1

# 1 algoritmas: intervalo dalijimo pusiau
min_task = dalijimo_pusiau.dal_pusiau_fun(f, 0, 10)
print(f"1) Intervalo dalijimo pusiau algortimas:\nminimumo taskas yra {min_task[0]}\nminimumas yra {f(min_task[0]):.12f}\natliktu zingsniu skaicius yra {min_task[1]}\nfunkciju skaiciavimu skaicius yra {min_task[2]}\n")

# 2 algoritmas: auksinio pjūvio
min_task2 = auksinis_pjuvis.auks_pjuv_fun(f, 0, 10)
print(f"2) Auksinio pjuvio algoritmas:\nminimumo taskas yra {min_task2[0]}\nminimumas yra {f(min_task2[0]):.12f}\natliktu zingsniu skaicius yra {min_task2[1]}\nfunkciju skaiciavimu skaicius yra {min_task2[2]}\n")

# 3 algoritmas: Niutono metodas
min_task3 = niutono.niutono_metodo_fun(f, 5)
print(f"3) Niutono metodo algoritmas:\nminimumo taskas yra {min_task3[0]}\nminimumas yra {f(min_task3[0]):.12f}\natliktu zingsniu skaicius yra {min_task3[1]}\nfunkciju skaiciavimu skaicius yra 0")


# Nubraižom pačią funkciją ant [0,10]
xx = np.linspace(0, 10, 1000)
yy = [f(x) for x in xx]
plt.plot(xx, yy, label="f(x)")

# Bandymo taškai
xs1 = min_task[3]
plt.scatter(xs1, [f(x) for x in xs1], s=20, marker="o", label="Dalijimo pusiau taškai")

xs2 = min_task2[3]
plt.scatter(xs2, [f(x) for x in xs2], s=20, marker="v", label="Auksinio pjūvio taškai")

xs3 = min_task3[2]
plt.scatter(xs3, [f(x) for x in xs3], s=20, marker="s", label="Niutono metodo taškai")

# Pažymime rastą minimumą
plt.scatter([min_task[0]], [f(min_task[0])], s=80, marker="*", label="Rastas minimumas")

plt.xlim(0, 10)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Tikslo funkcija ir bandymo taškai")
plt.grid(True)
plt.legend()
plt.show()