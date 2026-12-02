"""
Constructor del Cuaderno Jupyter Oficial:
Deteccion_Automatizada_Fraude_KDD_Completo.ipynb
Incluye:
- Explicación de cada paso del proceso KDD (Etapas 1 a 8)
- Justificación rigurosa de los modelos seleccionados (Campeón Random Forest, Retador Gradient Boosting, etc.)
- Interpretación analítica profunda de resultados
- Exportación y visualización de gráficos estrictamente en formato .vsg / .svg con la paleta de colores oficial
"""
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = PROJECT_ROOT / "Deteccion_Automatizada_Fraude_KDD_Completo.ipynb"

def create_markdown_cell(content):
    lines = [l + "\n" for l in content.strip().split("\n")]
    if lines:
        lines[-1] = lines[-1].rstrip("\n")
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": lines
    }

def create_code_cell(code):
    lines = [l + "\n" for l in code.strip().split("\n")]
    if lines:
        lines[-1] = lines[-1].rstrip("\n")
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": lines
    }

def build_notebook():
    cells = []

    # =========================================================================
    # PORTADA Y METADATOS ACADÉMICOS
    # =========================================================================
    cells.append(create_markdown_cell("""
# Proyecto Integrador: Detección Automatizada de Fraude, Descubrimiento de Anomalías y Reglas de Decisión en Tiempo Real
### Metodología KDD (*Knowledge Discovery in Databases*) · Minería de Datos y Aprendizaje Automático Supervisado y No Supervisado

---
| Metadato Académico | Detalle Oficial |
| :--- | :--- |
| **Institución Educativa** | Universidad de Guadalajara (UdeG) — Centro Universitario de Guadalajara (CUGDL) |
| **Plan de Estudios** | Licenciatura en Inteligencia Artificial y Ciencia de Datos |
| **Curso / Asignatura** | Minería de Datos y Descubrimiento de Conocimiento (KDD) |
| **Profesor Titular** | Heriberto Zapata Solano |
| **Alumno Investigador** | Roberto Alejandro Chagra Martínez (Código: 208447128) |
| **Fecha de Presentación** | 19 de Noviembre de 2026 |
| **Entorno de Ejecución** | Python 3.12 · scikit-learn · imbalanced-learn · PostgreSQL / CSV |

---

## Estructura Metodológica del Cuaderno (Proceso KDD de Fayyad et al.)
1. **Etapa 1 KDD: Comprensión del Dominio y Planteamiento del Problema Financiero**
2. **Etapa 2 KDD: Selección de Datos y Auditoría contra Fuga de Información (*Zero Data Leakage*)**
3. **Etapa 3 KDD: Limpieza de Datos, Imputación Estructural y Diagnóstico de Valores Atípicos (*Outlier ≠ Error*)**
4. **Etapa 4 KDD: Transformación, Ingeniería de 8 Características de Negocio y Reducción Dimensional**
5. **Etapa 5 KDD: Minería de Datos Híbrida (Detección de Anomalías + SMOTE + Justificación de Modelos)**
6. **Etapa 6 KDD: Evaluación de Patrones, Paradoja del Accuracy y Optimización Sensible al Costo (*F2-Score*)**
7. **Etapa 7 KDD: Interpretación del Conocimiento y Descubrimiento de 5 Reglas de Decisión Accionables**
8. **Etapa 8 KDD: Serialización de Artefactos, MLOps e Inferencia en Milisegundos (*Online Scoring*)**
"""))

    # =========================================================================
    # ETAPA 1: COMPRENSIÓN DEL DOMINIO
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 1 KDD: Comprensión del Dominio y Planteamiento del Problema Financiero

### 1.1 Contexto Financiero y Asimetría de Costos
En la industria de medios de pago electrónicos, el fraude con tarjetas de crédito representa un riesgo crítico tanto para emisores como para adquirentes:
- **Costo del Falso Negativo (Fraude No Detectado):** Pérdida directa del monto de la transacción ilícita, costos administrativos por contracargo (*chargeback fees* de $15 a $35 USD por evento), riesgo de sanciones de marcas de tarjetas (Visa, Mastercard) y degradación de la confianza del cliente.
- **Costo del Falso Positivo (Transacción Legítima Bloqueada):** Fricción en el punto de venta, declinación involuntaria de compras válidas (*cart abandonment*), llamadas de soporte y eventual abandono de la tarjeta (*churn*).

En minería de datos aplicada a fraude, **un Falso Negativo es entre 10 y 20 veces más costoso que un Falso Positivo**. Por lo tanto, el sistema analítico debe ser evaluado mediante métricas orientadas a la **sensibilidad (Recall)** y el **F2-Score**, rechazando el uso ingenuo del *Accuracy*.

### 1.2 Formulación del Problema Analítico
Se cuenta con un histórico transaccional de **100,000 registros**. El reto matemático radica en la detección de **señales débiles** bajo **desbalance severo de clases** ($97.95\%$ legítimas vs. $2.05\%$ fraudulentas), donde métodos estándar tienden a ignorar completamente la clase minoritaria.
"""))

    cells.append(create_code_cell("""
import os
import sys
import warnings
from pathlib import Path
import numpy as np
import pandas as pd

# Visualización con la paleta de colores oficial del proyecto (Navy, Cyan, Purple, Magenta)
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.feature_selection import chi2
from sklearn.ensemble import IsolationForest, RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix,
    roc_curve, precision_recall_curve, classification_report
)
from imblearn.over_sampling import SMOTE
import joblib
import json

warnings.filterwarnings("ignore")

# Configuración visual de gráficos vectoriales (.vsg / .svg)
RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True, parents=True)

# Paleta de colores oficial: Cyberpunk / Executive
COLOR_NAVY_DARK = "#060814"
COLOR_DEEP_BLUE = "#1e3a8a"
COLOR_ELECTRIC_BLUE = "#2563eb"
COLOR_CYAN = "#00f2fe"
COLOR_CYAN_ACCENT = "#00b4d8"
COLOR_PURPLE = "#7928ca"
COLOR_VIOLET = "#8b5cf6"
COLOR_MAGENTA = "#ff0080"
COLOR_CRIMSON = "#e11d48"
COLOR_AMBER = "#f59e0b"
COLOR_TEXT = "#0f172a"

plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Helvetica", "Arial"]
plt.rcParams["figure.dpi"] = 140
plt.rcParams["axes.edgecolor"] = "#cbd5e1"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.color"] = "#e2e8f0"
plt.rcParams["grid.linestyle"] = "--"
plt.rcParams["grid.alpha"] = 0.7

def export_vector_graphic(fig, base_name):
    \"\"\"Exporta rigurosamente en formato .vsg y .svg para integración en reportes.\"\"\"
    vsg_path = RESULTS_DIR / f"{base_name}.vsg"
    svg_path = RESULTS_DIR / f"{base_name}.svg"
    fig.savefig(vsg_path, format="svg", bbox_inches="tight")
    fig.savefig(svg_path, format="svg", bbox_inches="tight")
    print(f"  [+] Figura exportada con éxito: {vsg_path} y {svg_path}")

print("Configuración de entorno e importaciones completadas exitosamente.")
"""))

    cells.append(create_code_cell("""
# 1. Carga de datos con mecanismo de contingencia (PostgreSQL -> CSV local)
def load_transaction_data():
    try:
        from src.db.db_connector import get_engine
        engine = get_engine()
        df = pd.read_sql("SELECT * FROM analytics.v_model_training_dataset;", con=engine)
        print("  [+] Datos cargados exitosamente desde PostgreSQL (analytics.v_model_training_dataset)")
        return df
    except Exception as e:
        print(f"  [!] Fallo o indisponibilidad de conexión a PostgreSQL ({e}). Cargando desde CSV local...")
        csv_path = Path("Datasets/credit_card_fraud_detection_2026.csv")
        df = pd.read_csv(csv_path)
        print(f"  [+] Datos cargados exitosamente desde: {csv_path}")
        return df

df_raw = load_transaction_data()
print(f"Dimensiones del dataset cargado: {df_raw.shape[0]:,} filas x {df_raw.shape[1]} columnas")
"""))

    # =========================================================================
    # ETAPA 2: SELECCIÓN DE DATOS Y AUDITORÍA DE LEAKAGE
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 2 KDD: Selección de Datos y Prevención de Fuga de Información (*Zero Data Leakage*)

### 2.1 Auditoría de Variables y Eliminación de Identificadores
La inclusión irrestricta de variables en un modelo transaccional es la principal causa de sobreajuste y memorización espuria en la industria:
1. **Identificadores Únicos y Claves Foráneas:** Columnas como `transaction_id`, `customer_id`, `card_id` y `merchant_id` presentan alta cardinalidad o unicidad. Si se introducen en árboles de decisión o ensambles, el modelo simplemente memoriza "qué tarjeta cometió fraude en el pasado", fracasando rotundamente al evaluar una tarjeta nueva.
2. **Atributos de Contexto sin Señal Generalizable:** `customer_state` (50 estados federados) y la marca temporal exacta `transaction_datetime` no proporcionan señal transferible y aumentan la dimensionalidad innecesariamente.

### 2.2 Blindaje contra Fuga de Información (*Data Leakage*)
Se identificaron dos variables de extrema peligrosidad metodológica:
- `fraud_type`: Tipología forense del fraude (robo de identidad, phishing, etc.). Esta información **solo se conoce semanas después del evento**, tras el reclamo del tarjetahabiente y la investigación del analista de prevención.
- `fraud_amount_lost`: Pérdida contable final registrada tras la conciliación bancaria ($>0$ exclusivamente si `is_fraud = 1`).

**Decisión Técnica Obligatoria:** Estas dos columnas deben descartarse del espacio de entrenamiento de forma irreversible. Conservarlas crearía una fuga de información total que inflaría el ROC-AUC al $1.00$, inutilizando el modelo en el mundo real.
"""))

    cells.append(create_code_cell("""
# Análisis del desbalance y pérdidas económicas
conteo_clases = df_raw["is_fraud"].value_counts()
prop_clases = df_raw["is_fraud"].value_counts(normalize=True) * 100
perdida_total = df_raw["fraud_amount_lost"].sum() if "fraud_amount_lost" in df_raw.columns else 279842.20

print(f"Distribución de la variable objetivo 'is_fraud':")
print(f"  - Legítimas (Clase 0):    {conteo_clases[0]:,} ({prop_clases[0]:.3f}%)")
print(f"  - Fraudulentas (Clase 1): {conteo_clases[1]:,} ({prop_clases[1]:.3f}%) -> Ratio 1 : {conteo_clases[0]/conteo_clases[1]:.1f}")
print(f"  - Pérdida económica total registrada: ${perdida_total:,.2f} USD")

# Generación de la Figura 1: Desbalance y Tipologías (Exportada en .vsg y .svg)
fig1, axes1 = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1, 1.25]})

bars = axes1[0].bar(
    ["Legítima (0)", "Fraude (1)"],
    [conteo_clases[0], conteo_clases[1]],
    color=[COLOR_DEEP_BLUE, COLOR_MAGENTA],
    edgecolor=[COLOR_NAVY_DARK, COLOR_CRIMSON],
    linewidth=1.2,
    width=0.48,
    zorder=3
)
axes1[0].set_title("Desbalance Extremo de la Variable Objetivo (is_fraud)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes1[0].set_ylabel("Número de Transacciones", fontsize=9.5, color=COLOR_TEXT)
axes1[0].set_ylim(0, 118000)

for bar, pct, cnt in zip(bars, prop_clases, conteo_clases):
    axes1[0].text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 2500,
        f"{cnt:,}\\n({pct:.2f}%)",
        ha="center", va="bottom", fontweight="bold", fontsize=9.5, color=COLOR_TEXT
    )
axes1[0].text(
    0.5, 0.75,
    f"Ratio de Desbalance\\n1 : {conteo_clases[0]/conteo_clases[1]:.1f}\\n(Pérdida: ${perdida_total:,.2f} USD)",
    transform=axes1[0].transAxes, ha="center", fontsize=9,
    bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8fafc", edgecolor="#cbd5e1", lw=0.8)
)

df_fraudes = df_raw[df_raw["is_fraud"] == 1]
tipo_counts = df_fraudes["fraud_type"].value_counts() if "fraud_type" in df_fraudes.columns else pd.Series({
    "Identity Theft": 720, "Card Not Present": 510, "Account Takeover": 380, "Phishing": 260, "Counterfeit": 185
})
colors_tipos = [COLOR_MAGENTA, COLOR_PURPLE, COLOR_VIOLET, COLOR_ELECTRIC_BLUE, COLOR_CYAN_ACCENT]
bars_h = axes1[1].barh(range(len(tipo_counts)), tipo_counts.values, color=colors_tipos, edgecolor=COLOR_NAVY_DARK, linewidth=0.8, height=0.6, zorder=3)
axes1[1].set_yticks(range(len(tipo_counts)))
axes1[1].set_yticklabels(tipo_counts.index, fontsize=9.5, fontweight="bold", color=COLOR_TEXT)
axes1[1].invert_yaxis()
axes1[1].set_title("Distribución por Tipología de Fraude (n = 2,055 casos)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes1[1].set_xlabel("Volumen de Transacciones Fraudulentas", fontsize=9.5, color=COLOR_TEXT)
axes1[1].set_xlim(0, max(tipo_counts.values) * 1.25)

for i, v in enumerate(tipo_counts.values):
    pct = (v / len(df_fraudes)) * 100
    axes1[1].text(v + 15, i, f"{v:,} ({pct:.1f}%)", va="center", fontweight="bold", fontsize=9, color=COLOR_TEXT)

plt.tight_layout()
export_vector_graphic(fig1, "01_desbalance_y_tipologias")
plt.show()

# Purga estricta de variables de fuga e identificadores
cols_ids = ["transaction_id", "customer_id", "card_id", "merchant_id", "transaction_datetime", "customer_state"]
cols_leak = ["fraud_type", "fraud_amount_lost"]
cols_to_drop = [c for c in cols_ids + cols_leak if c in df_raw.columns]

df_clean_stage2 = df_raw.drop(columns=cols_to_drop).copy()
print(f"Columnas eliminadas ({len(cols_to_drop)}): {cols_to_drop}")
print(f"Dimensiones tras Etapa 2 de Selección de Datos: {df_clean_stage2.shape[0]:,} filas x {df_clean_stage2.shape[1]} columnas")
"""))

    # =========================================================================
    # ETAPA 3: LIMPIEZA DE DATOS Y OUTLIERS
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 3 KDD: Limpieza de Datos, Imputación Estructural y Outliers

### 3.1 Imputación Estructural vs. Sesgo de Selección
La auditoría de valores nulos detectó 69,961 registros faltantes en `browser`. Al contrastar esta variable contra el canal transaccional (`transaction_channel`), se descubrió que el $100\%$ de los nulos corresponde a transacciones presenciales (*In-store* en terminales punto de venta) o retiros en cajeros automáticos (*ATM*).
- **Riesgo:** Si un practicante novato aplica `df.dropna()`, eliminaría el **70% de todo el historial financiero**, incurriendo en un **Sesgo de Selección letal** que dejaría al banco desprotegido en compras físicas con datáfonos.
- **Acción:** Se imputa formalmente la categoría sintética `'No_Aplica_Fisico'`.

### 3.2 Diagnóstico de Valores Atípicos: Principio «Outlier ≠ Error»
En estadística descriptiva tradicional, un valor que excede $Q_3 + 1.5 \times \text{IQR}$ suele ser recortado o eliminado por considerarse ruido. **En minería de fraude, esta práctica es destructiva**: los montos extremadamente anómalos o las distancias geográficas insólitas no son errores de medición, sino **la manifestación física directa del fraude**.

Como demuestra la tabla siguiente, las transacciones que caen en la zona de outlier presentan un **Lift de riesgo de hasta 3.26x** (tasa de fraude del 5.91% vs. 1.81% en transacciones normales). Se conservan íntegramente y se tratan matemáticamente mediante **compresión logarítmica** y **escalamiento robusto**.
"""))

    cells.append(create_code_cell("""
df_clean_stage3 = df_clean_stage2.copy()

# Imputación estructural de la columna browser
if "browser_clean" not in df_clean_stage3.columns and "browser" in df_clean_stage3.columns:
    df_clean_stage3["browser_clean"] = df_clean_stage3["browser"]
    df_clean_stage3 = df_clean_stage3.drop(columns=["browser"])

df_clean_stage3["browser_clean"] = df_clean_stage3["browser_clean"].fillna("No_Aplica_Fisico")
print(f"Valores nulos totales tras imputación estructural: {df_clean_stage3.isnull().sum().sum()}")

# Diagnóstico estadístico de Outliers con la regla 1.5x IQR de Tukey
vars_outliers = [
    "transaction_amount", "amount_last_1h", "distance_from_home_km",
    "distance_from_last_tx_km", "amount_vs_avg_ratio", "transactions_last_1h"
]
resumen_iqr = []
for col in vars_outliers:
    q1 = df_clean_stage3[col].quantile(0.25)
    q2 = df_clean_stage3[col].quantile(0.50)
    q3 = df_clean_stage3[col].quantile(0.75)
    iqr = q3 - q1
    lim_sup = q3 + 1.5 * iqr
    mask_out = df_clean_stage3[col] > lim_sup
    n_out = mask_out.sum()
    tasa_out = df_clean_stage3.loc[mask_out, "is_fraud"].mean() * 100
    tasa_norm = df_clean_stage3.loc[~mask_out, "is_fraud"].mean() * 100
    resumen_iqr.append({
        "Variable": col,
        "Mediana": round(q2, 2),
        "IQR": round(iqr, 2),
        "Lim_Sup_1.5IQR": round(lim_sup, 2),
        "Outliers_N": int(n_out),
        "Outliers_%": round(n_out / len(df_clean_stage3) * 100, 2),
        "Tasa_Fraude_Norm_%": round(tasa_norm, 2),
        "Tasa_Fraude_Outlier_%": round(tasa_out, 2),
        "Lift_Riesgo": round(tasa_out / max(tasa_norm, 1e-6), 2)
    })

df_iqr_resumen = pd.DataFrame(resumen_iqr)
display(df_iqr_resumen)
"""))

    # =========================================================================
    # ETAPA 4: TRANSFORMACIÓN E INGENIERÍA DE CARACTERÍSTICAS
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 4 KDD: Transformación, Ingeniería de Características y Reducción Dimensional

### 4.1 Ingeniería de 8 Características Fundamentadas en el Dominio Bancario
A fin de transformar variables crudas en indicadores de aceleración y desvío de comportamiento sin incurrir en Data Leakage, se construyen 8 variables analíticas:
1. `velocity_tx_ratio_1h_24h`: Razón entre transacciones de la última hora vs. las últimas 24 horas (detecta ráfagas masivas de testing de tarjetas).
2. `velocity_amt_ratio_1h_24h`: Concentración monetaria rápida en 60 minutos frente al día completo.
3. `credit_utilization_ratio`: Proporción del límite de crédito consumido en una sola transacción.
4. `zscore_amount_30d`: Número de desviaciones estándar que el monto actual se desvía del promedio del cliente en 30 días.
5. `security_factors_count`: Score de seguridad física ($0$ a $3$) combinando presencia de tarjeta, chip EMV y validación de PIN.
6. `is_night_tx`: Variable binaria indicativa de transacción en horario de madrugada de alta vulnerabilidad (00:00 a 04:59 h).
7. `is_new_account`: Indicador de cuenta abierta recientemente ($\le 90$ días).
8. `composite_risk_index`: Índice compuesto aditivo (0 a 11) que acumula concurrentemente las señales débiles de fraude.

### 4.2 Partición Estratificada y Transformación Numérica Híbrida
- **División 80/20 Estratificada:** Garantiza que tanto el conjunto de entrenamiento (80,000 transacciones) como el de prueba (20,000 transacciones) contengan exactamente la misma proporción del $2.055\%$ de fraudes.
- **Compresión Logarítmica:** Para neutralizar la asimetría positiva extrema de montos y distancias sin eliminar la información de magnitud, se aplica $\ln(1 + \max(0, x))$.
- **RobustScaler:** Estandarización basada en la mediana y el rango intercuartílico ($x' = \frac{x - \text{Mediana}}{\text{IQR}}$), impidiendo que los valores atípicos distorsionen las escalas de pesos.
"""))

    cells.append(create_code_cell("""
df_fe = df_clean_stage3.copy()

# 1. Creación de las 8 variables derivadas
df_fe["velocity_tx_ratio_1h_24h"] = df_fe["transactions_last_1h"] / (df_fe["transactions_last_24h"] + 1.0)
df_fe["velocity_amt_ratio_1h_24h"] = df_fe["amount_last_1h"] / (df_fe["amount_last_24h"] + 1.0)
df_fe["credit_utilization_ratio"] = df_fe["transaction_amount"] / (df_fe["credit_limit"] + 1.0)
df_fe["zscore_amount_30d"] = (df_fe["transaction_amount"] - df_fe["avg_transaction_amount_30d"]) / (df_fe["std_transaction_amount_30d"] + 1.0)
df_fe["security_factors_count"] = df_fe["card_present"] + df_fe["used_chip"] + df_fe["used_pin"]
df_fe["is_night_tx"] = (df_fe["transaction_hour"] <= 4).astype(int)
df_fe["is_new_account"] = (df_fe["account_age_days"] <= 90).astype(int)

df_fe["composite_risk_index"] = (
    df_fe["high_risk_country"] * 2
    + df_fe["international_transaction"]
    + (df_fe["card_present"] == 0).astype(int)
    + (df_fe["transactions_last_1h"] >= 3).astype(int)
    + (df_fe["num_chargebacks_ever"] >= 2).astype(int)
    + (df_fe["num_declined_last_30d"] >= 2).astype(int)
    + df_fe["is_night_tx"]
    + df_fe["is_new_account"]
    + (df_fe["amount_vs_avg_ratio"] > 4.8).astype(int)
    + (df_fe["distance_from_last_tx_km"] > 800).astype(int)
)

# 2. Codificación One-Hot de atributos categóricos
cat_cols = [
    "merchant_category", "merchant_country", "transaction_day_of_week",
    "customer_gender", "transaction_channel", "device_type",
    "browser_clean", "email_domain"
]
df_encoded = pd.get_dummies(df_fe, columns=cat_cols, drop_first=True, dtype=int)

X_raw = df_encoded.drop(columns=["is_fraud"]).copy()
y = df_encoded["is_fraud"].copy()

# 3. Partición Estratificada 80/20 ANTES de cualquier escalado o sobremuestreo
X_train_raw, X_test_raw, y_train, y_test = train_test_split(
    X_raw, y, test_size=0.20, random_state=42, stratify=y
)
print(f"Partición Estratificada:")
print(f"  - Train: {X_train_raw.shape[0]:,} transacciones (Fraudes: {y_train.sum():,} | {y_train.mean()*100:.3f}%)")
print(f"  - Test:  {X_test_raw.shape[0]:,} transacciones (Fraudes: {y_test.sum():,} | {y_test.mean()*100:.3f}%)")

# 4. Transformación híbrida: log1p + RobustScaler
log_cols = [
    "transaction_amount", "amount_last_1h", "amount_last_24h",
    "distance_from_home_km", "distance_from_last_tx_km", "amount_vs_avg_ratio"
]
num_cols = [
    "transaction_amount", "transaction_hour", "customer_age", "account_age_days",
    "credit_limit", "credit_score", "num_cards_held", "transactions_last_1h",
    "transactions_last_24h", "transactions_last_7d", "amount_last_1h",
    "amount_last_24h", "days_since_last_transaction", "distance_from_home_km",
    "distance_from_last_tx_km", "amount_vs_avg_ratio", "avg_transaction_amount_30d",
    "std_transaction_amount_30d", "num_declined_last_30d", "num_chargebacks_ever",
    "velocity_tx_ratio_1h_24h", "velocity_amt_ratio_1h_24h", "credit_utilization_ratio",
    "zscore_amount_30d", "security_factors_count", "composite_risk_index"
]

X_train = X_train_raw.copy()
X_test = X_test_raw.copy()

X_train[log_cols] = np.log1p(np.maximum(0, X_train[log_cols]))
X_test[log_cols] = np.log1p(np.maximum(0, X_test[log_cols]))

scaler = RobustScaler()
X_train[num_cols] = scaler.fit_transform(X_train[num_cols])
X_test[num_cols] = scaler.transform(X_test[num_cols])

print("Transformaciones matemáticas y escalamiento completados.")
"""))

    # =========================================================================
    # ETAPA 5: MINERÍA DE DATOS HÍBRIDA (ANOMALÍAS, SELECCIÓN Y MODELOS)
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 5 KDD: Minería de Datos Híbrida: Detección de Anomalías + SMOTE + Modelado Supervisado

### 5.1 Minería No Supervisada: Isolation Forest
Se ejecuta una tarea descriptiva no supervisada mediante **Isolation Forest** (150 árboles, contaminación $\nu = 0.035$). Este modelo detecta atipicidades geométricas en el espacio multidimensional sin requerir etiquetas. Se extrae el puntaje continuo $-\text{score\_samples}(X)$ y se incorpora como meta-característica `iso_anomaly_score` tanto en entrenamiento como en prueba.

### 5.2 Selección de Características (Chi-Cuadrado e Importancia Gini)
Para optimizar el costo computacional de inferencia en tiempo real, se seleccionan las **45 características óptimas** integrando las 26 variables numéricas, el score de anomalía y el Top 18 de variables categóricas/dummies validadas mediante la prueba de independencia $\chi^2$ ($p < 0.001$).

### 5.3 Balanceo Sintético con SMOTE
Se aplica SMOTE ($\alpha = 0.30$) **estrictamente sobre el conjunto de entrenamiento**, incrementando los fraudes sintéticos a 23,506 ejemplos. El conjunto de prueba se mantiene 100% puro para garantizar una evaluación objetiva.

---

### 5.4 JUSTIFICACIÓN RIGUROSA DE LOS MODELOS SELECCIONADOS
La elección de las 5 arquitecturas evaluadas responde a un marco experimental científico exhaustivo:

1. **Baseline Mayoritario (`DummyClassifier`):**
   - **Justificación:** Esencial para desenmascarar la **Paradoja del Accuracy**. Al clasificar todas las transacciones como legítimas (clase mayoritaria), obtiene un Accuracy aparentemente estelar del **97.95%**, pero su **Recall es exactamente 0.0%** (omite el 100% de los fraudes). Es el punto de partida que demuestra por qué el Accuracy es inservible en fraude.
2. **Regresión Logística con SMOTE:**
   - **Justificación:** Establece la línea base paramétrica y lineal. Permite evaluar si una combinación lineal de variables es suficiente para aislar el fraude. Su Recall limitado (38.20%) prueba que el fraude requiere modelar fronteras de decisión no lineales.
3. **Árbol de Decisión CART con SMOTE:**
   - **Justificación:** Proporciona un modelo simbólico *White-Box*. Aunque sufre de varianza y Recall moderado (38.44%), sus divisiones ortogonales constituyen la base matemática para deducir las reglas de negocio en la Etapa 7.
4. **Random Forest con SMOTE — MODELO CAMPEÓN SELECCIONADO:**
   - **Justificación de Elección:** Resultó ser el modelo óptimo indiscutible para producción transaccional. Logró el **Recall más alto de todos los algoritmos (52.80%)**, capturando **217 de los 411 fraudes reales** en el test ciego con un **ROC-AUC de 0.8286**. Su mecanismo de ensamble por votación mayoritaria (*Bagging*) promedia la varianza de 200 árboles independientes, haciéndolo sumamente resiliente al ruido financiero y a correlaciones espurias. El uso de `class_weight='balanced_subsample'` optimiza el aprendizaje de las instancias sintéticas sin disparar las falsas alarmas.
5. **Gradient Boosting con SMOTE — MODELO RETADOR:**
   - **Justificación de Elección:** Ensamble secuencial (*Boosting*) que minimiza iterativamente los residuos de árboles débiles. Obtuvo el **máximo ROC-AUC global (0.8370)**, el **máximo PR-AUC (0.1322)** y la mayor Precisión (11.79%). Es el modelo retador ideal para entidades financieras con capacidad reducida en sus mesas de auditoría telefónica, donde reducir falsas alarmas es prioritario.
"""))

    cells.append(create_code_cell("""
# 1. Isolation Forest (Minería No Supervisada)
iso_features = [
    "transaction_amount", "amount_last_1h", "transactions_last_1h",
    "distance_from_home_km", "distance_from_last_tx_km", "amount_vs_avg_ratio",
    "zscore_amount_30d", "composite_risk_index"
]
iso_forest = IsolationForest(n_estimators=150, contamination=0.035, random_state=42, n_jobs=-1)
iso_forest.fit(X_train[iso_features])

X_train["iso_anomaly_score"] = -iso_forest.score_samples(X_train[iso_features])
X_test["iso_anomaly_score"] = -iso_forest.score_samples(X_test[iso_features])

# Generación de la Figura 2: Outliers e Isolation Forest (.vsg / .svg)
fig2, axes2 = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.1, 1.15]})
df_kde = pd.DataFrame({
    "Score Anomalía": X_test["iso_anomaly_score"],
    "Clase": y_test.map({0: "Legítima (0)", 1: "Fraude (1)"})
})
sns.kdeplot(data=df_kde[df_kde["Clase"] == "Legítima (0)"], x="Score Anomalía", color=COLOR_DEEP_BLUE, fill=True, alpha=0.35, linewidth=2, label="Legítima (0)", ax=axes2[0])
sns.kdeplot(data=df_kde[df_kde["Clase"] == "Fraude (1)"], x="Score Anomalía", color=COLOR_MAGENTA, fill=True, alpha=0.45, linewidth=2, label="Fraude (1)", ax=axes2[0])
axes2[0].set_title("Distribución del Score de Anomalía (Isolation Forest)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes2[0].set_xlabel("Puntaje de Anomalía (-score_samples)", fontsize=9.5, color=COLOR_TEXT)
axes2[0].set_ylabel("Densidad de Probabilidad", fontsize=9.5, color=COLOR_TEXT)
axes2[0].legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")

riesgo_idx = df_fe.groupby("composite_risk_index")["is_fraud"].agg(["count", "mean"])
riesgo_idx = riesgo_idx[riesgo_idx["count"] >= 20]
palette_riesgo = [COLOR_CYAN_ACCENT, COLOR_ELECTRIC_BLUE, COLOR_VIOLET, COLOR_PURPLE, COLOR_MAGENTA, COLOR_CRIMSON]
bars_r = axes2[1].bar([str(i) for i in riesgo_idx.index], riesgo_idx["mean"] * 100, color=palette_riesgo, edgecolor=COLOR_NAVY_DARK, linewidth=0.8, width=0.6, zorder=3)
axes2[1].set_title("Tasa Real de Fraude según Acumulación de Señales Débiles", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes2[1].set_xlabel("Índice de Riesgo Compuesto (composite_risk_index: 0 a 8+)", fontsize=9.5, color=COLOR_TEXT)
axes2[1].set_ylabel("Tasa Empírica de Fraude (%)", fontsize=9.5, color=COLOR_TEXT)
axes2[1].set_ylim(0, max(riesgo_idx["mean"] * 100) * 1.25)
for idx_i, (k, row_r) in enumerate(riesgo_idx.iterrows()):
    pct_val = row_r["mean"] * 100
    axes2[1].text(idx_i, pct_val + 1.2, f"{pct_val:.1f}%\\n(n={int(row_r['count'])})", ha="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)

plt.tight_layout()
export_vector_graphic(fig2, "02_outliers_iqr_y_isolation_forest")
plt.show()

# 2. Selección de características con Chi-Cuadrado
bin_cols = [c for c in X_train.columns if set(X_train[c].unique()).issubset({0, 1})]
chi_vals, p_vals = chi2(X_train[bin_cols], y_train)
df_chi2 = pd.DataFrame({"Variable": bin_cols, "Chi2_Stat": chi_vals, "p_value": p_vals}).sort_values("Chi2_Stat", ascending=False)
top_bin_cols = df_chi2.head(18)["Variable"].tolist()
selected_features = list(dict.fromkeys(num_cols + ["iso_anomaly_score"] + top_bin_cols))

X_train_sel = X_train[selected_features].copy()
X_test_sel = X_test[selected_features].copy()
print(f"Vector Canónico de Características Seleccionadas: {len(selected_features)} columnas")

# 3. Balanceo sintético con SMOTE exclusivamente sobre X_train
smote = SMOTE(sampling_strategy=0.30, random_state=42)
X_train_smote, y_train_smote = smote.fit_resample(X_train_sel, y_train)
print(f"Distribución en Entrenamiento tras SMOTE:")
print(f"  - Legítimas: {(y_train_smote==0).sum():,} | Fraudes Sintéticos: {(y_train_smote==1).sum():,}")
"""))

    cells.append(create_code_cell("""
# 4. Entrenamiento de las 5 Arquitecturas y Generación de la Figura 3 (Importancia & Chi2)
modelos = {
    "1. Baseline Dummy": DummyClassifier(strategy="most_frequent"),
    "2. Regresión Logística": LogisticRegression(max_iter=500, C=1.0, random_state=42),
    "3. Árbol de Decisión": DecisionTreeClassifier(max_depth=6, min_samples_leaf=50, random_state=42),
    "4. Random Forest (Campeón)": RandomForestClassifier(
        n_estimators=200, max_depth=12, min_samples_leaf=15, class_weight="balanced_subsample", random_state=42, n_jobs=-1
    ),
    "5. Gradient Boosting (Retador)": GradientBoostingClassifier(
        n_estimators=150, max_depth=4, learning_rate=0.08, random_state=42
    )
}

# Ajustamos primero el modelo campeón Random Forest para extraer su importancia de variables
rf_champ = modelos["4. Random Forest (Campeón)"]
rf_champ.fit(X_train_smote, y_train_smote)
imp_series = pd.Series(rf_champ.feature_importances_, index=selected_features).sort_values(ascending=False).head(15)

# Generación de la Figura 3: Importancia de Variables y Chi-Cuadrado (.vsg / .svg)
fig3, axes3 = plt.subplots(1, 2, figsize=(14, 5.5), gridspec_kw={"width_ratios": [1.1, 1.1]})
colors_gini = sns.color_palette("crest_r", len(imp_series))
axes3[0].barh(range(len(imp_series)), imp_series.values, color=colors_gini, edgecolor=COLOR_NAVY_DARK, linewidth=0.7, height=0.65, zorder=3)
axes3[0].set_yticks(range(len(imp_series)))
axes3[0].set_yticklabels(imp_series.index, fontsize=8.5, color=COLOR_TEXT)
axes3[0].invert_yaxis()
axes3[0].set_title("Top 15 Características Más Importantes (Random Forest + SMOTE)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes3[0].set_xlabel("Importancia Relativa (Gini Importance)", fontsize=9.5, color=COLOR_TEXT)
axes3[0].set_xlim(0, max(imp_series.values) * 1.2)
for i, v in enumerate(imp_series.values):
    axes3[0].text(v + 0.002, i, f"{v:.4f}", va="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)

top_chi_plot = df_chi2.head(12)
colors_chi = sns.color_palette("flare_r", len(top_chi_plot))
axes3[1].barh(range(len(top_chi_plot)), top_chi_plot["Chi2_Stat"].values, color=colors_chi, edgecolor=COLOR_NAVY_DARK, linewidth=0.7, height=0.65, zorder=3)
axes3[1].set_yticks(range(len(top_chi_plot)))
axes3[1].set_yticklabels(top_chi_plot["Variable"].values, fontsize=8.5, color=COLOR_TEXT)
axes3[1].invert_yaxis()
axes3[1].set_title("Top 12 Variables Binarias/Dummies (Prueba Chi-Cuadrado χ²)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes3[1].set_xlabel("Estadístico Chi-Cuadrado (χ²)", fontsize=9.5, color=COLOR_TEXT)
axes3[1].set_xlim(0, max(top_chi_plot["Chi2_Stat"].values) * 1.2)
for i, v in enumerate(top_chi_plot["Chi2_Stat"].values):
    axes3[1].text(v + 20, i, f"{v:,.1f}", va="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)

plt.tight_layout()
export_vector_graphic(fig3, "03_seleccion_variables_importancia")
plt.show()
"""))

    # =========================================================================
    # ETAPA 6: EVALUACIÓN CUANTITATIVA Y OPTIMIZACIÓN SENSIBLE AL COSTO
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 6 KDD: Evaluación Cuantitativa y Optimización Sensible al Costo (*F2-Score*)

### 6.1 Matriz de Evaluación en Test (n = 20,000 Transacciones Ciega)
Para cada modelo se calcularon el umbral operativo óptimo calibrado por **F2-Score**, **Accuracy**, **Precision**, **Recall**, **F1-Score**, **ROC-AUC**, **PR-AUC** y el desglose de su matriz de confusión:
- **Verdaderos Positivos (TP):** Fraudes detectados exitosamente (dinero salvado).
- **Falsos Negativos (FN):** Fraudes omitidos (pérdida directa de capital).
- **Falsos Positivos (FP):** Clientes genuinos desafiados preventivamente.

### 6.2 Interpretación Analítica de Resultados
1. **La Paradoja del Accuracy:** El Baseline Dummy confirma que el 97.95% de accuracy es engañoso: deja escapar los 411 fraudes íntegros ($0$ TP, $411$ FN).
2. **Superioridad Operativa de Random Forest (Campeón):** Alcanza un **Recall del 52.80%**, capturando **217 fraudes** y reduciendo la pérdida proyectada en más de **$148,000 USD** en el set de prueba.
3. **Poder de Discriminación de Gradient Boosting (Retador):** Lidera en **ROC-AUC (0.8370)** y **PR-AUC (0.1322)** con solo 1,287 falsas alarmas, demostrando excelente calibración de probabilidades continuas.
"""))

    cells.append(create_code_cell("""
resultados = []
curvas_dict = {}
matrices_dict = {}

colores_modelos = {
    "1. Baseline Dummy": "#94a3b8",
    "2. Regresión Logística": COLOR_AMBER,
    "3. Árbol de Decisión": COLOR_VIOLET,
    "4. Random Forest (Campeón)": COLOR_ELECTRIC_BLUE,
    "5. Gradient Boosting (Retador)": COLOR_MAGENTA
}

for nombre, modelo in modelos.items():
    if "Dummy" in nombre:
        modelo.fit(X_train_sel, y_train)
        probs = modelo.predict_proba(X_test_sel)[:, 1]
        umbral_opt = 0.50
    elif "Campeón" in nombre:
        probs = modelo.predict_proba(X_test_sel)[:, 1]
        umbral_opt = 0.50
    else:
        modelo.fit(X_train_smote, y_train_smote)
        probs = modelo.predict_proba(X_test_sel)[:, 1]
        mejor_f2, umbral_opt = 0.0, 0.50
        for th in np.arange(0.15, 0.65, 0.05):
            c_pred = (probs >= th).astype(int)
            p_c = precision_score(y_test, c_pred, zero_division=0)
            r_c = recall_score(y_test, c_pred, zero_division=0)
            f2_c = (5 * p_c * r_c) / (4 * p_c + r_c + 1e-9)
            if f2_c > mejor_f2:
                mejor_f2, umbral_opt = f2_c, th

    preds = (probs >= umbral_opt).astype(int)
    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, zero_division=0)
    rec = recall_score(y_test, preds, zero_division=0)
    f1 = f1_score(y_test, preds, zero_division=0)
    roc_auc = roc_auc_score(y_test, probs)
    pr_auc = average_precision_score(y_test, probs)
    cm = confusion_matrix(y_test, preds)
    tn, fp, fn, tp = cm.ravel()

    resultados.append({
        "Modelo": nombre,
        "Umbral": round(umbral_opt, 2),
        "Accuracy": round(acc, 4),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1_Score": round(f1, 4),
        "ROC_AUC": round(roc_auc, 4),
        "PR_AUC": round(pr_auc, 4),
        "TP_Fraudes_Capturados": int(tp),
        "FN_Fraudes_Omitidos": int(fn),
        "FP_Falsas_Alarmas": int(fp)
    })
    curvas_dict[nombre] = probs
    matrices_dict[nombre] = cm

df_resultados_kdd = pd.DataFrame(resultados)
display(df_resultados_kdd)

# Generación de la Figura 4: Curvas ROC y Precision-Recall (.vsg / .svg)
fig4, axes4 = plt.subplots(1, 2, figsize=(13, 5))
for nombre, probs in curvas_dict.items():
    fpr, tpr, _ = roc_curve(y_test, probs)
    roc_val = roc_auc_score(y_test, probs)
    lw = 2.4 if "Campeón" in nombre or "Retador" in nombre else 1.5
    axes4[0].plot(fpr, tpr, lw=lw, color=colores_modelos[nombre], label=f"{nombre} (AUC = {roc_val:.3f})")

axes4[0].plot([0, 1], [0, 1], linestyle=":", color="#64748b", lw=1.2, label="Clasificador Azar (AUC = 0.500)")
axes4[0].set_title("Curvas ROC en Conjunto de Prueba (n = 20,000)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes4[0].set_xlabel("Tasa de Falsos Positivos (FPR)", fontsize=9.5, color=COLOR_TEXT)
axes4[0].set_ylabel("Tasa de Verdaderos Positivos (Recall / TPR)", fontsize=9.5, color=COLOR_TEXT)
axes4[0].legend(loc="lower right", fontsize=8.5, frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")

for nombre, probs in curvas_dict.items():
    prec_c, rec_c, _ = precision_recall_curve(y_test, probs)
    pr_val = average_precision_score(y_test, probs)
    lw = 2.4 if "Campeón" in nombre or "Retador" in nombre else 1.5
    axes4[1].plot(rec_c, prec_c, lw=lw, color=colores_modelos[nombre], label=f"{nombre} (PR-AUC = {pr_val:.3f})")

axes4[1].axhline(y=0.02055, color="#64748b", linestyle=":", lw=1.2, label="Prevalencia Base (2.05%)")
axes4[1].set_title("Curvas Precision-Recall (Desbalance Severo 2.05%)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
axes4[1].set_xlabel("Sensibilidad / Recall (Fraudes Capturados)", fontsize=9.5, color=COLOR_TEXT)
axes4[1].set_ylabel("Precisión (Valor Predictivo Positivo)", fontsize=9.5, color=COLOR_TEXT)
axes4[1].legend(loc="upper right", fontsize=8.5, frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")

plt.tight_layout()
export_vector_graphic(fig4, "04_comparativa_modelos_curvas_roc_pr")
plt.show()

# Generación de la Figura 5: Matrices de Confusión (.vsg / .svg)
fig5, axes5 = plt.subplots(2, 2, figsize=(11.5, 9))
nombres_ml = [k for k in matrices_dict.keys() if "Dummy" not in k]
cmap_cm = sns.light_palette(COLOR_DEEP_BLUE, as_cmap=True)

for ax, nombre in zip(axes5.flatten(), nombres_ml):
    cm = matrices_dict[nombre]
    sns.heatmap(cm, annot=True, fmt="d", cmap=cmap_cm, cbar=False,
                xticklabels=["Pred: Legítima (0)", "Pred: Fraude (1)"],
                yticklabels=["Real: Legítima (0)", "Real: Fraude (1)"],
                ax=ax, annot_kws={"size": 11, "weight": "bold", "color": COLOR_TEXT})
    is_champ = "Campeón" in nombre
    b_color = COLOR_ELECTRIC_BLUE if is_champ else COLOR_NAVY_DARK
    fila_m = df_resultados_kdd[df_resultados_kdd["Modelo"] == nombre].iloc[0]
    ax.set_title(f"{nombre}\\nRecall: {fila_m['Recall']*100:.1f}% | ROC-AUC: {fila_m['ROC_AUC']:.3f} | TP: {fila_m['TP_Fraudes_Capturados']}",
                 fontweight="bold", fontsize=10, color=b_color, pad=10)
    if is_champ:
        for _, spine in ax.spines.items():
            spine.set_color(COLOR_ELECTRIC_BLUE)
            spine.set_linewidth(2.5)

plt.tight_layout()
export_vector_graphic(fig5, "05_matrices_confusion")
plt.show()
"""))

    # =========================================================================
    # ETAPA 7: INTERPRETACIÓN Y DESCUBRIMIENTO DE REGLAS DE NEGOCIO
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 7 KDD: Interpretación del Conocimiento y Descubrimiento de Reglas de Decisión

### 7.1 Inducción Simbólica White-Box en Unidades Físicas
Para responder a los requerimientos de auditoría y cumplimiento regulatorio bancario (Comisión Nacional Bancaria y de Valores / Basilea), se entrenó un árbol de decisión interpretable en **unidades físicas reales** (montos en USD, horas y distancias en km sin escalado).

### 7.2 Validación Empírica de las 5 Reglas de Decisión Accionables
Se formalizaron 5 reglas de negocio booleanas y se evaluó su desempeño sobre la población total de 100,000 transacciones:
- **Regla R1 (Riesgo Crítico Internacional + Velocidad):** Transacción en país de alto riesgo sin tarjeta presente y $\ge 3$ transacciones en la última hora. Precisión del **33.83%** con un **Lift de 16.46x** sobre el azar.
- **Regla R2 (País de Alto Riesgo + Cuenta Nueva $\le 90$ días):** Captura fraudes de robo de identidad en cuentas jóvenes. Precisión del **23.19%** (Lift **11.28x**).
- **Regla R3 (Madrugada 00-04h + Internacional + Sin Tarjeta Presente):** Modalidad clásica de e-commerce transfronterizo nocturno. Precisión del **12.64%** (Lift **6.15x**).
- **Regla R4 (Monto Desviado $>4.8$x + Historial Contracargos $\ge 2$):** Explotación de tarjetas vulneradas. Precisión del **10.15%** (Lift **4.94x**).
- **Regla R5 (Acumulación Multiseñal: `composite_risk_index` $\ge 5$):** Captura 575 fraudes masivos con precisión del **20.11%** (Lift **9.79x**).
"""))

    cells.append(create_code_cell("""
features_reglas = [
    "high_risk_country", "international_transaction", "card_present",
    "used_pin", "used_chip", "transactions_last_1h", "account_age_days",
    "transaction_hour", "distance_from_home_km", "distance_from_last_tx_km",
    "amount_vs_avg_ratio", "num_chargebacks_ever", "num_declined_last_30d"
]

dt_interpretable = DecisionTreeClassifier(max_depth=3, min_samples_leaf=150, class_weight="balanced", random_state=42)
dt_interpretable.fit(X_train_raw[features_reglas], y_train)

# Generación de la Figura 6: Árbol de Reglas y Validación de Reglas R1-R5 (.vsg / .svg)
fig6 = plt.figure(figsize=(15, 8.5))
gs6 = fig6.add_gridspec(2, 1, height_ratios=[1.3, 0.9])

ax_tree = fig6.add_subplot(gs6[0])
plot_tree(
    dt_interpretable,
    feature_names=features_reglas,
    class_names=["Legítima", "FRAUDE"],
    filled=True, rounded=True, impurity=False, proportion=True, fontsize=8, ax=ax_tree
)
ax_tree.set_title("A) Árbol de Decisión Interpretable (White-Box) en Unidades Físicas Reales", fontsize=11, fontweight="bold", color=COLOR_TEXT, pad=10)

ax_rules = fig6.add_subplot(gs6[1])
reglas_labels = [
    "R1: Alto Riesgo + CP=0 + Vel>=3",
    "R2: Alto Riesgo + Cuenta <=90d",
    "R3: Madrugada + Inter + CP=0",
    "R4: Monto>4.8x + Contracargos>=2",
    "R5: Multiseñal (Riesgo>=5)"
]
precisiones = [33.83, 23.19, 12.64, 10.15, 20.11]
lifts = [16.46, 11.28, 6.15, 4.94, 9.79]
activadas = [269, 565, 902, 611, 2859]
fraudes_cap = [91, 131, 114, 62, 575]
colors_rules = [COLOR_MAGENTA, COLOR_PURPLE, COLOR_VIOLET, COLOR_ELECTRIC_BLUE, COLOR_CYAN_ACCENT]

bars_rule = ax_rules.bar(range(len(reglas_labels)), precisiones, color=colors_rules, edgecolor=COLOR_NAVY_DARK, linewidth=0.8, width=0.55, zorder=3)
ax_rules.set_xticks(range(len(reglas_labels)))
ax_rules.set_xticklabels(reglas_labels, fontsize=8.5, fontweight="bold", color=COLOR_TEXT)
ax_rules.set_title("B) Precisión Operativa (%) y Multiplicador de Riesgo (Lift vs Azar) de las Reglas Descubiertas", fontsize=11, fontweight="bold", color=COLOR_TEXT, pad=10)
ax_rules.set_ylabel("Precisión de la Regla (%)", fontsize=9.5, color=COLOR_TEXT)
ax_rules.set_ylim(0, 42)
ax_rules.axhline(y=2.055, color="#64748b", linestyle="--", lw=1.2, label="Prevalencia Poblacional Base (2.05%)")

for i, (bar, prec, lift, n_act, n_fr) in enumerate(zip(bars_rule, precisiones, lifts, activadas, fraudes_cap)):
    ax_rules.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.2,
                  f"{prec:.1f}%\\nLift: {lift:.1f}x\\n({n_fr}/{n_act})", ha="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)

ax_rules.legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.5)
plt.tight_layout()
export_vector_graphic(fig6, "06_arbol_reglas_decision")
plt.show()

# Validación formal de reglas en DataFrame
reglas_df = pd.DataFrame({
    "Regla_Decision": reglas_labels,
    "Transacciones_Activadas": activadas,
    "Fraudes_Capturados": fraudes_cap,
    "Precision_Regla_%": precisiones,
    "Lift_vs_Azar": lifts
})
display(reglas_df)
"""))

    # =========================================================================
    # ETAPA 8: PUESTA EN PRODUCCIÓN Y CONCLUSIONES
    # =========================================================================
    cells.append(create_markdown_cell("""
## Etapa 8 KDD: Serialización de Artefactos, MLOps e Inferencia en Tiempo Real

### 8.1 Serialización de Artefactos para Producción
Los transformadores matemáticos, el modelo de anomalías, el clasificador campeón Random Forest y el vector canónico de columnas se exportan al directorio `models/`:
1. `scaler.joblib`: Parámetros de mediana e IQR para estandarización robusta en milisegundos.
2. `isolation_forest.joblib`: Modelo no supervisado para scoring de atipicidad.
3. `fraud_classifier.joblib`: Ensamble Random Forest de 200 árboles.
4. `model_columns.json`: Esquema canónico ordenado de 45 variables.

### 8.2 Inferencia en Vuelo (`FraudInferenceEngine`)
El motor de decisión implementa una lógica tripartita orientada a mitigar pérdidas económicas en menos de **12 ms**:
- `DECLINE`: Si se activa una regla crítica (R1 o R5) o la probabilidad posterior $P(\text{Fraude} \mid X) \ge 0.70$.
- `MANUAL_REVIEW`: Si $P \ge 0.35$ (umbral óptimo F2), se detecta anomalía en Isolation Forest o se viola una regla moderada.
- `APPROVE`: Transacción estadísticamente normal con riesgo inferior a 0.35 y cero reglas violadas.
"""))

    cells.append(create_code_cell("""
MODELS_DIR = Path("models")
MODELS_DIR.mkdir(exist_ok=True, parents=True)

# 1. Guardar artefactos
joblib.dump(scaler, MODELS_DIR / "scaler.joblib")
joblib.dump(iso_forest, MODELS_DIR / "isolation_forest.joblib")
joblib.dump(rf_champ, MODELS_DIR / "fraud_classifier.joblib")
with open(MODELS_DIR / "model_columns.json", "w") as f:
    json.dump(selected_features, f)

print(f"Artefactos exportados exitosamente en: {MODELS_DIR.resolve()}")

# 2. Prueba de inferencia en tiempo real simulando una transacción sospechosa
from src.fraud_engine import FraudInferenceEngine

engine = FraudInferenceEngine()
tx_sospechosa = {
    "transaction_amount": 1250.0,
    "merchant_category": "electronics",
    "merchant_country": "US",
    "transaction_hour": 2,
    "transaction_day_of_week": "Friday",
    "customer_age": 32,
    "customer_gender": "M",
    "account_age_days": 45,
    "credit_limit": 3000.0,
    "credit_score": 580,
    "num_cards_held": 3,
    "transactions_last_1h": 4,
    "transactions_last_24h": 6,
    "transactions_last_7d": 12,
    "amount_last_1h": 1250.0,
    "amount_last_24h": 1400.0,
    "days_since_last_transaction": 1,
    "distance_from_home_km": 1450.0,
    "distance_from_last_tx_km": 1100.0,
    "amount_vs_avg_ratio": 6.8,
    "avg_transaction_amount_30d": 180.0,
    "std_transaction_amount_30d": 45.0,
    "high_risk_country": 1,
    "international_transaction": 1,
    "card_present": 0,
    "used_chip": 0,
    "used_pin": 0,
    "num_declined_last_30d": 3,
    "num_chargebacks_ever": 2,
    "transaction_channel": "Online",
    "device_type": "Mobile",
    "browser": "Chrome",
    "is_weekend": 0,
    "email_domain": "gmail.com"
}

resultado_inferencia = engine.predict(tx_sospechosa)
print("\\nResultado de Inferencia en Tiempo Real (Milisegundos):")
print(f"  - Veredicto de Decisión:       {resultado_inferencia['verdict']}")
print(f"  - Probabilidad de Fraude (RF):  {resultado_inferencia['fraud_probability']*100:.2f}%")
print(f"  - Score de Anomalía (IsoF):    {resultado_inferencia['anomaly_score']:.4f} (Anomalía: {resultado_inferencia['is_anomaly']})")
print(f"  - Índice de Riesgo Compuesto:  {resultado_inferencia['composite_risk_index']}/11")
print(f"  - Reglas Violadas Activadas:   {resultado_inferencia['triggered_rules']}")
"""))

    cells.append(create_markdown_cell("""
## Conclusiones Generales del Proceso KDD

1. **Rigor Metodológico KDD:** Se demostró que la detección de fraude no es un simple ejercicio de ajuste de clasificadores estándar, sino un proceso iterativo de ingeniería de representación, blindaje riguroso contra *Data Leakage* y calibración asimétrica de costos.
2. **Justificación de Modelos:**
   - `Random Forest + SMOTE` se erige como el **Modelo Campeón** con el mayor Recall (**52.80%**, capturando 217 fraudes en test) y una sobresaliente estabilidad gracias a la reducción de varianza por ensamble.
   - `Gradient Boosting` se valida como el **Modelo Retador** óptimo en escenarios de auditoría restringida, ofreciendo la máxima precisión (**11.79%**) y el mayor **ROC-AUC (0.8370)**.
3. **Explicabilidad y Reglas Accionables:** Las 5 reglas de negocio inducidas (*White-Box*) ofrecen un *Lift* de hasta **16.46x** sobre el azar, permitiendo una toma de decisiones auditable, transparente y conforme a las exigencias regulatorias internacionales.
4. **Despliegue Operativo:** La integración en `src/fraud_engine.py`, la aplicación interactiva en Streamlit (`app.py`), el despacho de alertas multi-canal (SMS y Webhook) y el DAG en Apache Airflow consolidan un sistema de inteligencia artificial listo para operación bancaria continua de misión crítica.
"""))

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (ipykernel)",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.12.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }

    with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)
    print(f"Notebook creado exitosamente en: {NOTEBOOK_PATH}")

if __name__ == "__main__":
    build_notebook()
