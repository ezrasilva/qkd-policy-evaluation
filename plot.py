import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ============================================================
# Configuração geral
# ============================================================
BASE_DIR = Path(".")
OUT_DIR = BASE_DIR / "figuras_artigo"
OUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", context="paper", font_scale=1.2)

# Paleta fixa para manter consistência visual no artigo
PALETTE = {
    "threshold": "#4C72B0",
    "on_demand": "#55A868",
    "hybrid": "#C44E52",
}

POLICY_ORDER = ["threshold", "on_demand", "hybrid"]
LOAD_ORDER = ["Moderada", "Sobrecarga", "Rajada (Burst)"]


# ============================================================
# Leitura dos dados
# ============================================================
df1 = pd.read_csv(BASE_DIR / "Exp1_Baseline_resultados.csv")
df2 = pd.read_csv(BASE_DIR / "Exp2_Carga_Burst_resultados.csv")
df3 = pd.read_csv(BASE_DIR / "Exp3_Limiares_resultados.csv")

# Garantir ordenação categórica
df1["policy"] = pd.Categorical(df1["policy"], categories=POLICY_ORDER, ordered=True)
df2["policy"] = pd.Categorical(df2["policy"], categories=POLICY_ORDER, ordered=True)
df2["load"] = pd.Categorical(df2["load"], categories=LOAD_ORDER, ordered=True)
df3["policy"] = pd.Categorical(df3["policy"], categories=["threshold", "hybrid"], ordered=True)

# ============================================================
# Funções auxiliares
# ============================================================
def savefig(name: str):
    plt.tight_layout()
    # Salva em PNG
    plt.savefig(OUT_DIR / name, dpi=300, bbox_inches="tight")
    # Salva em PDF (substitui extensão .png por .pdf)
    pdf_name = name.replace(".png", ".pdf")
    plt.savefig(OUT_DIR / pdf_name, dpi=300, bbox_inches="tight", format="pdf")
    plt.close()


# ============================================================
# Figura 1 - Baseline: taxa de atendimento por política
# ============================================================
plt.figure(figsize=(7, 4.5))
sns.barplot(
    data=df1,
    x="policy",
    y="service_rate",
    order=POLICY_ORDER,
    palette=PALETTE,
    errorbar="sd",
    capsize=0.1,
)
plt.xlabel("Política")
plt.ylabel("Taxa de atendimento")
plt.title("Comparação básica entre políticas")
savefig("fig1_baseline_service_rate.png")


# ============================================================
# Figura 2 - Experimento 2: taxa de atendimento por cenário e política
# ============================================================
plt.figure(figsize=(8, 5))
sns.barplot(
    data=df2,
    x="load",
    y="service_rate",
    hue="policy",
    hue_order=POLICY_ORDER,
    order=LOAD_ORDER,
    palette=PALETTE,
    errorbar="sd",
    capsize=0.1,
)
plt.xlabel("Cenário de carga")
plt.ylabel("Taxa de atendimento")
plt.title("Taxa de atendimento sob diferentes condições de carga")
plt.legend(title="Política")
savefig("fig2_load_service_rate.png")


# ============================================================
# Figura 3 - Experimento 2: eventos de reposição por cenário e política
# ============================================================
plt.figure(figsize=(8, 5))
sns.barplot(
    data=df2,
    x="load",
    y="replenishment_events",
    hue="policy",
    hue_order=POLICY_ORDER,
    order=LOAD_ORDER,
    palette=PALETTE,
    errorbar="sd",
    capsize=0.1,
)
plt.xlabel("Cenário de carga")
plt.ylabel("Eventos de reposição")
plt.title("Custo operacional sob diferentes condições de carga")
plt.legend(title="Política")
savefig("fig3_load_replenishment.png")


# ============================================================
# Figura 4 - Sensibilidade ao limiar: taxa de atendimento × limiar
# ============================================================
plt.figure(figsize=(8, 5))
sns.lineplot(
    data=df3,
    x="threshold",
    y="service_rate",
    hue="policy",
    hue_order=["threshold", "hybrid"],
    palette=PALETTE,
    estimator="mean",
    errorbar="sd",
    marker="o",
    linewidth=2.0,
)
plt.xlabel("Limiar (bits)")
plt.ylabel("Taxa de atendimento")
plt.title("Sensibilidade ao limiar")
plt.legend(title="Política")
savefig("fig4_threshold_service_rate.png")


# ============================================================
# Figura 5 - Heatmap: taxa de atendimento no experimento 2
# ============================================================
pivot_service = (
    df2.groupby(["policy", "load"], observed=False)["service_rate"]
    .mean()
    .reset_index()
    .pivot(index="policy", columns="load", values="service_rate")
    .reindex(index=POLICY_ORDER, columns=LOAD_ORDER)
)

plt.figure(figsize=(7, 4))
sns.heatmap(
    pivot_service,
    annot=True,
    fmt=".3f",
    cmap="YlGnBu",
    cbar_kws={"label": "Taxa de atendimento"},
)
plt.xlabel("Cenário de carga")
plt.ylabel("Política")
plt.title("Heatmap da taxa de atendimento")
savefig("fig5_heatmap_service_rate.png")


# ============================================================
# Figura 6 - Heatmap: eventos de reposição no experimento 2
# ============================================================
pivot_repl = (
    df2.groupby(["policy", "load"], observed=False)["replenishment_events"]
    .mean()
    .reset_index()
    .pivot(index="policy", columns="load", values="replenishment_events")
    .reindex(index=POLICY_ORDER, columns=LOAD_ORDER)
)

plt.figure(figsize=(7, 4))
sns.heatmap(
    pivot_repl,
    annot=True,
    fmt=".1f",
    cmap="OrRd",
    cbar_kws={"label": "Eventos de reposição"},
)
plt.xlabel("Cenário de carga")
plt.ylabel("Política")
plt.title("Heatmap dos eventos de reposição")
savefig("fig6_heatmap_replenishment.png")


# ============================================================
# Figura 7 - Baseline: ocupação média do buffer
# ============================================================
plt.figure(figsize=(7, 4.5))
sns.barplot(
    data=df1,
    x="policy",
    y="avg_buffer_occupancy_bits",
    order=POLICY_ORDER,
    palette=PALETTE,
    errorbar="sd",
    capsize=0.1,
)
plt.xlabel("Política")
plt.ylabel("Ocupação média do buffer (bits)")
plt.title("Ocupação média do buffer no cenário base")
savefig("fig7_baseline_buffer.png")


# ============================================================
# Figura 8 - Sensibilidade ao limiar: reposição × limiar
# ============================================================
plt.figure(figsize=(8, 5))
sns.lineplot(
    data=df3,
    x="threshold",
    y="replenishment_events",
    hue="policy",
    hue_order=["threshold", "hybrid"],
    palette=PALETTE,
    estimator="mean",
    errorbar="sd",
    marker="o",
    linewidth=2.0,
)
plt.xlabel("Limiar (bits)")
plt.ylabel("Eventos de reposição")
plt.title("Sensibilidade do custo operacional ao limiar")
plt.legend(title="Política")
savefig("fig8_threshold_replenishment.png")


print(f"Figuras salvas em: {OUT_DIR.resolve()}")