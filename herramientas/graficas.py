#!/usr/bin/env python3
"""Genera las gráficas de docs/img/analisis y pruebas/resumen.csv a partir de los CSV de pruebas/.

Uso (desde la raíz del repo):  python3 herramientas/graficas.py .
Requiere matplotlib.
"""
import csv, glob, os, statistics, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
REPO = sys.argv[1]; OUT = os.path.join(REPO, "docs", "img", "analisis"); os.makedirs(OUT, exist_ok=True)
BLUE, GRAY, TXT, TXT2, GRID = "#257de0", "#9c9c9c", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TXT2,
    "xtick.color": TXT2, "ytick.color": TXT2, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 160})
ORDEN = [("pelado","Cable pelado","ref"),("original","Antena original","ref"),
 ("alambre_soldado","Alambre soldado","p"),("alambre_soldado_quieto","Alambre soldado, quieto","p"),
 ("alambre_soldado_repeticion","Alambre soldado, repetición","p"),
 ("armada_cobre_en_corto","Armada, 1.ª medición","p"),("armada_cobre_en_corto_apuntada","Armada, apuntada","p"),
 ("solo_reflector_cobre_en_corto","Solo reflector, en corto","p"),("solo_reflector_vivo_sin_cobre","Solo reflector, vivo sin cobre","p"),
 ("pu36_unida_con_cinta","Pu-36 unida con cinta","p")]
data = {}
for f in sorted(glob.glob(os.path.join(REPO, "pruebas", "2026-*", "mediciones.csv"))):
    for r in csv.DictReader(open(f, encoding="utf-8")):
        data.setdefault(r["configuracion"], []).append(r)
res = []
for k, nombre, tipo in ORDEN:
    v = data[k]; pct = [int(r["senal_pct"]) for r in v if r["senal_pct"]]
    m = statistics.mean(pct); res.append((k, nombre, tipo, pct, m, m*0.6-100, int(v[0]["redes_vistas"])))
with open(os.path.join(REPO, "pruebas", "resumen.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["configuracion","escaneos","senal_pct_promedio","senal_pct_min","senal_pct_max","dbm_aprox_promedio","redes_vistas_1er_escaneo"])
    for k,n,t,p,m,d,rv in res: w.writerow([k,len(p),round(m,1),min(p),max(p),round(d),rv])

# 1) resumen dBm
fig, ax = plt.subplots(figsize=(8, 5.6))
y = list(range(len(res)))[::-1]
for yi, (k,n,t,p,m,d,rv) in zip(y, res):
    ax.barh(yi, d+100, left=-100, height=0.6, color=GRAY if t=="ref" else BLUE)
    lab = f"{d:.0f} dBm" + ("  (tope del adaptador)" if m >= 99 else "  (7 de 8 escaneos en el tope)" if k=="pu36_unida_con_cinta" else "")
    ax.text(d+1, yi, lab, va="center", color=TXT, fontsize=9)
ax.axvline(-50, color=TXT2, ls="--", lw=1); ax.text(-49, -0.75, "meta: alambre solo (≈ −50)", color=TXT2, fontsize=8, ha="left")
ax.set_yticks(y, [r[1] for r in res], color=TXT); ax.set_xlim(-100, 0)
ax.set_xlabel("Señal promedio de la red de prueba (dBm, más cerca de 0 es mejor)")
ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_title("Señal por configuración (19–21/11/2026, mismo sitio)", loc="left", color=TXT, fontsize=12)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=GRAY,label="Referencia"),Patch(color=BLUE,label="Pu-36 en construcción")], loc="upper center", bbox_to_anchor=(0.4,-0.13), ncol=2, frameon=False)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "senal_por_configuracion.png")); plt.close(fig)

# 2) escaneo a escaneo (small multiples)
fig, axs = plt.subplots(2, 5, figsize=(12, 5), sharey=True)
for ax, (k,n,t,p,m,d,rv) in zip(axs.flat, res):
    c = GRAY if t=="ref" else BLUE
    ax.plot(range(1,len(p)+1), p, color=c, lw=2, marker="o", ms=4)
    ax.set_title(n, fontsize=9, color=TXT, loc="left"); ax.set_ylim(0, 105); ax.set_xticks(range(1,len(p)+1))
    ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
for ax in axs[:,0]: ax.set_ylabel("Señal (%)")
for ax in axs[1]: ax.set_xlabel("Escaneo")
fig.suptitle("Señal escaneo a escaneo: las caídas a 9 % son contactos que se movieron", x=0.01, ha="left", color=TXT, fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "escaneo_a_escaneo.png")); plt.close(fig)

# 3) redes vistas
fig, ax = plt.subplots(figsize=(8, 5))
for yi, (k,n,t,p,m,d,rv) in zip(y, res):
    ax.barh(yi, rv, height=0.6, color=GRAY if t=="ref" else BLUE); ax.text(rv+0.6, yi, str(rv), va="center", color=TXT, fontsize=9)
ax.set_yticks(y, [r[1] for r in res], color=TXT); ax.set_xlabel("Redes vistas en el primer escaneo")
ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_title("Cuántas redes capta cada configuración", loc="left", color=TXT, fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "redes_vistas.png")); plt.close(fig)

# 4) universidad
u = list(csv.DictReader(open(os.path.join(REPO,"pruebas","2026-11-23_universidad-redes-cercanas","redes.csv"), encoding="utf-8")))
fig, ax = plt.subplots(figsize=(9, 4))
xs = range(len(u)); vals = [int(r["dbm_aprox"]) for r in u]
ax.bar(xs, [v+100 for v in vals], bottom=-100, width=0.7, color=BLUE)
ax.set_xticks(list(xs), [r["red"].replace("red_","") for r in u], fontsize=8)
ax.set_ylim(-100, -40); ax.set_ylabel("dBm aprox."); ax.set_xlabel("Red (anónima, ordenada por señal)")
ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
for i in (0, len(u)-1): ax.text(i, vals[i]+1, str(vals[i]), ha="center", color=TXT, fontsize=8)
ax.set_title(f"Pu-36 en la universidad (23/11): {len(u)} redes distintas en 8 escaneos", loc="left", color=TXT, fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "universidad_redes.png")); plt.close(fig)
for r in res: print(r[0], len(r[3]), round(r[4],1), round(r[5]), r[6], min(r[3]), max(r[3]))
