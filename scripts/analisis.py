import json
import matplotlib.pyplot as plt
from collections import Counter
import os

LOG_FILE = os.path.expanduser("~/proyectos/honeypot/logs/intentos.json")

with open(LOG_FILE, "r") as f:
    data = json.load(f)

print(f"\n{'='*40}")
print(f"  REMANENT SOLUTIONS — HONEYPOT REPORT")
print(f"{'='*40}")
print(f"  Total intentos capturados: {len(data)}")
print(f"  IPs únicas:                {len(set(i['ip'] for i in data))}")
print(f"  Usuarios únicos probados:  {len(set(i['usuario'] for i in data))}")
print(f"  Passwords únicas probadas: {len(set(i['password'] for i in data))}")
print(f"{'='*40}\n")

usuarios  = Counter(i["usuario"]  for i in data)
passwords = Counter(i["password"] for i in data)

print("Top 5 usuarios más probados:")
for u, c in usuarios.most_common(5):
    print(f"  {u:<20} {c} veces")

print("\nTop 5 passwords más probadas:")
for p, c in passwords.most_common(5):
    print(f"  {p:<20} {c} veces")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.patch.set_facecolor("#0d1117")

for ax in axes:
    ax.set_facecolor("#161b22")
    ax.tick_params(colors="#8b949e")
    ax.spines[:].set_color("#30363d")
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color("#8b949e")

top_usuarios  = usuarios.most_common(7)
top_passwords = passwords.most_common(7)

# Gráfica usuarios
nombres, valores = zip(*top_usuarios)
axes[0].barh(nombres, valores, color="#5b6af0")
axes[0].set_title("Usuarios más atacados", color="#e6edf3", pad=12)
axes[0].set_xlabel("Intentos", color="#8b949e")
axes[0].invert_yaxis()

# Gráfica passwords
nombres2, valores2 = zip(*top_passwords)
axes[1].barh(nombres2, valores2, color="#3fb950")
axes[1].set_title("Passwords más probadas", color="#e6edf3", pad=12)
axes[1].set_xlabel("Intentos", color="#8b949e")
axes[1].invert_yaxis()

plt.suptitle("Remanent Solutions — Honeypot Attack Analysis",
             color="#ffffff", fontsize=13, fontweight="bold", y=1.02)
plt.tight_layout()

output = os.path.expanduser("~/proyectos/honeypot/informe/grafica.png")
plt.savefig(output, dpi=150, bbox_inches="tight", facecolor="#0d1117")
print(f"\n[+] Gráfica guardada en: {output}")
plt.show()
