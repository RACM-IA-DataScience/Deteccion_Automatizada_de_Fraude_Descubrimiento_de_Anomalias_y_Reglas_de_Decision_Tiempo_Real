"""
Generador de Gráficas Vectoriales (.vsg / .svg) para el Proyecto KDD de Detección de Fraude
Paleta de colores: Cyberpunk / Executive Navy-Cyan-Purple-Magenta (inspirada en la portada del PDF)
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import RobustScaler
from sklearn.feature_selection import chi2
from sklearn.ensemble import IsolationForest, RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    roc_curve,
    roc_auc_score,
    precision_recall_curve,
    average_precision_score,
    confusion_matrix,
    precision_score,
    recall_score
)
from imblearn.over_sampling import SMOTE

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True, parents=True)

# Paleta oficial inspirada en el PDF de referencia
COLOR_NAVY_DARK = "#060814"
COLOR_NAVY_MED = "#0f172a"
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
COLOR_MUTED = "#64748b"
COLOR_BG_LIGHT = "#ffffff"

# Configuración global de Matplotlib
plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Helvetica", "Arial"]
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["figure.dpi"] = 150
plt.rcParams["axes.edgecolor"] = "#cbd5e1"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.color"] = "#e2e8f0"
plt.rcParams["grid.linestyle"] = "--"
plt.rcParams["grid.alpha"] = 0.7

def save_vector_figure(fig, base_name):
    """Guarda la figura en formato .vsg y .svg para estricta compatibilidad."""
    svg_path = RESULTS_DIR / f"{base_name}.svg"
    vsg_path = RESULTS_DIR / f"{base_name}.vsg"
    fig.savefig(svg_path, format="svg", bbox_inches="tight")
    fig.savefig(vsg_path, format="svg", bbox_inches="tight")
    print(f"  [+] Guardado: {svg_path.name} y {vsg_path.name}")

def main():
    print("=" * 80)
    print("GENERACIÓN DE GRÁFICAS VECTORIALES (.VSG / .SVG) - PALETA EJECUTIVA / CYBERPUNK")
    print("=" * 80)
    
    # 1. Cargar Dataset
    csv_path = PROJECT_ROOT / "Datasets" / "credit_card_fraud_detection_2026.csv"
    print(f"Cargando dataset desde: {csv_path}")
    df = pd.read_csv(csv_path)
    print(f"Dataset cargado: {df.shape[0]:,} filas x {df.shape[1]} columnas")
    
    # =========================================================================
    # FIGURA 1: Desbalance de Clases y Tipologías de Fraude
    # =========================================================================
    print("\nGenerando Figura 1: Desbalance y Tipologías de Fraude...")
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1, 1.25]})
    
    conteo_clases = df["is_fraud"].value_counts()
    prop_clases = df["is_fraud"].value_counts(normalize=True) * 100
    
    bars = axes[0].bar(
        ["Legítima (0)", "Fraude (1)"],
        [conteo_clases[0], conteo_clases[1]],
        color=[COLOR_DEEP_BLUE, COLOR_MAGENTA],
        edgecolor=[COLOR_NAVY_DARK, COLOR_CRIMSON],
        linewidth=1.2,
        width=0.48,
        zorder=3
    )
    axes[0].set_title("Desbalance Extremo de la Variable Objetivo (is_fraud)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[0].set_ylabel("Número de Transacciones", fontsize=9.5, color=COLOR_TEXT)
    axes[0].set_ylim(0, 118000)
    
    for bar, pct, cnt in zip(bars, prop_clases, conteo_clases):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 2500,
            f"{cnt:,}\n({pct:.2f}%)",
            ha="center",
            va="bottom",
            fontweight="bold",
            fontsize=9.5,
            color=COLOR_TEXT
        )
    axes[0].text(
        0.5, 0.75,
        f"Ratio de Desbalance\n1 : {conteo_clases[0]/conteo_clases[1]:.1f}\n(Pérdida: $279,842 USD)",
        transform=axes[0].transAxes,
        ha="center",
        fontsize=9,
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8fafc", edgecolor="#cbd5e1", lw=0.8)
    )
    
    df_fraudes = df[df["is_fraud"] == 1]
    tipo_counts = df_fraudes["fraud_type"].value_counts()
    
    # Gradiente de color para las tipologías
    colors_tipos = [COLOR_MAGENTA, COLOR_PURPLE, COLOR_VIOLET, COLOR_ELECTRIC_BLUE, COLOR_CYAN_ACCENT]
    bars_h = axes[1].barh(
        range(len(tipo_counts)),
        tipo_counts.values,
        color=colors_tipos,
        edgecolor=COLOR_NAVY_DARK,
        linewidth=0.8,
        height=0.6,
        zorder=3
    )
    axes[1].set_yticks(range(len(tipo_counts)))
    axes[1].set_yticklabels(tipo_counts.index, fontsize=9.5, fontweight="bold", color=COLOR_TEXT)
    axes[1].invert_yaxis()
    axes[1].set_title("Distribución por Tipología de Fraude (n = 2,055 casos)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[1].set_xlabel("Volumen de Transacciones Fraudulentas", fontsize=9.5, color=COLOR_TEXT)
    axes[1].set_xlim(0, max(tipo_counts.values) * 1.25)
    
    for i, v in enumerate(tipo_counts.values):
        pct = (v / len(df_fraudes)) * 100
        axes[1].text(v + 15, i, f"{v:,} ({pct:.1f}%)", va="center", fontweight="bold", fontsize=9, color=COLOR_TEXT)
        
    plt.tight_layout()
    save_vector_figure(fig, "01_desbalance_y_tipologias")
    plt.close(fig)
    
    # =========================================================================
    # PREPROCESAMIENTO Y FEATURE ENGINEERING PARA LAS SIGUIENTES FIGURAS
    # =========================================================================
    # Eliminación de identificadores y variables de fuga
    columnas_identificadores = ["transaction_id", "customer_id", "card_id", "merchant_id", "transaction_datetime", "customer_state"]
    columnas_leakage = ["fraud_type", "fraud_amount_lost"]
    df = df.drop(columns=columnas_identificadores + columnas_leakage).copy()
    
    # Imputación estructural
    if "browser_clean" not in df.columns and "browser" in df.columns:
        df["browser_clean"] = df["browser"]
    df["browser_clean"] = df["browser_clean"].fillna("No_Aplica_Fisico")
    
    # Ingeniería de Características
    df["velocity_tx_ratio_1h_24h"] = df["transactions_last_1h"] / (df["transactions_last_24h"] + 1.0)
    df["velocity_amt_ratio_1h_24h"] = df["amount_last_1h"] / (df["amount_last_24h"] + 1.0)
    df["credit_utilization_ratio"] = df["transaction_amount"] / (df["credit_limit"] + 1.0)
    df["zscore_amount_30d"] = (df["transaction_amount"] - df["avg_transaction_amount_30d"]) / (df["std_transaction_amount_30d"] + 1.0)
    df["security_factors_count"] = df["card_present"] + df["used_chip"] + df["used_pin"]
    df["is_night_tx"] = (df["transaction_hour"] <= 4).astype(int)
    df["is_new_account"] = (df["account_age_days"] <= 90).astype(int)
    
    df["composite_risk_index"] = (
        df["high_risk_country"] * 2
        + df["international_transaction"]
        + (df["card_present"] == 0).astype(int)
        + (df["transactions_last_1h"] >= 3).astype(int)
        + (df["num_chargebacks_ever"] >= 2).astype(int)
        + (df["num_declined_last_30d"] >= 2).astype(int)
        + df["is_night_tx"]
        + df["is_new_account"]
        + (df["amount_vs_avg_ratio"] > 4.8).astype(int)
        + (df["distance_from_last_tx_km"] > 800).astype(int)
    )
    
    # Codificación One-Hot
    cat_cols = [
        "merchant_category", "merchant_country", "transaction_day_of_week",
        "customer_gender", "transaction_channel", "device_type",
        "browser_clean", "email_domain"
    ]
    df_encoded = pd.get_dummies(df, columns=cat_cols, drop_first=True, dtype=int)
    
    X_orig = df_encoded.drop(columns=["is_fraud"]).copy()
    y = df_encoded["is_fraud"].copy()
    
    # Split 80/20 Estratificado
    X_train_raw, X_test_raw, y_train, y_test = train_test_split(
        X_orig, y, test_size=0.20, random_state=42, stratify=y
    )
    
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
    
    # Isolation Forest
    iso_features = [
        "transaction_amount", "amount_last_1h", "transactions_last_1h",
        "distance_from_home_km", "distance_from_last_tx_km", "amount_vs_avg_ratio",
        "zscore_amount_30d", "composite_risk_index"
    ]
    iso_forest = IsolationForest(n_estimators=150, contamination=0.035, random_state=42, n_jobs=-1)
    iso_forest.fit(X_train[iso_features])
    
    X_train["iso_anomaly_score"] = -iso_forest.score_samples(X_train[iso_features])
    X_test["iso_anomaly_score"] = -iso_forest.score_samples(X_test[iso_features])
    
    # =========================================================================
    # FIGURA 2: Isolation Forest Anomaly Score y Tasa según Índice de Riesgo
    # =========================================================================
    print("Generando Figura 2: Outliers e Isolation Forest...")
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.1, 1.15]})
    
    df_kde = pd.DataFrame({
        "Score Anomalía": X_test["iso_anomaly_score"],
        "Clase": y_test.map({0: "Legítima (0)", 1: "Fraude (1)"})
    })
    
    sns.kdeplot(
        data=df_kde[df_kde["Clase"] == "Legítima (0)"],
        x="Score Anomalía",
        color=COLOR_DEEP_BLUE,
        fill=True,
        alpha=0.35,
        linewidth=2,
        label="Legítima (0)",
        ax=axes[0]
    )
    sns.kdeplot(
        data=df_kde[df_kde["Clase"] == "Fraude (1)"],
        x="Score Anomalía",
        color=COLOR_MAGENTA,
        fill=True,
        alpha=0.45,
        linewidth=2,
        label="Fraude (1)",
        ax=axes[0]
    )
    axes[0].set_title("Distribución del Score de Anomalía (Isolation Forest)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[0].set_xlabel("Puntaje de Anomalía (-score_samples)", fontsize=9.5, color=COLOR_TEXT)
    axes[0].set_ylabel("Densidad de Probabilidad", fontsize=9.5, color=COLOR_TEXT)
    axes[0].legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")
    
    # Subplot B: Tasa de Fraude según composite_risk_index
    riesgo_idx = df.groupby("composite_risk_index")["is_fraud"].agg(["count", "mean"])
    riesgo_idx = riesgo_idx[riesgo_idx["count"] >= 20]
    
    # Gradiente de color según el riesgo
    palette_riesgo = [COLOR_CYAN_ACCENT, COLOR_ELECTRIC_BLUE, COLOR_VIOLET, COLOR_PURPLE, COLOR_MAGENTA, COLOR_CRIMSON]
    if len(riesgo_idx) > len(palette_riesgo):
        palette_riesgo = sns.color_palette("flare", len(riesgo_idx))
    else:
        palette_riesgo = palette_riesgo[:len(riesgo_idx)]
        
    bars_r = axes[1].bar(
        [str(i) for i in riesgo_idx.index],
        riesgo_idx["mean"] * 100,
        color=palette_riesgo,
        edgecolor=COLOR_NAVY_DARK,
        linewidth=0.8,
        width=0.6,
        zorder=3
    )
    axes[1].set_title("Tasa Real de Fraude según Acumulación de Señales Débiles", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[1].set_xlabel("Índice de Riesgo Compuesto (composite_risk_index: 0 a 8+)", fontsize=9.5, color=COLOR_TEXT)
    axes[1].set_ylabel("Tasa Empírica de Fraude (%)", fontsize=9.5, color=COLOR_TEXT)
    axes[1].set_ylim(0, max(riesgo_idx["mean"] * 100) * 1.25)
    
    for idx_i, (k, row_r) in enumerate(riesgo_idx.iterrows()):
        pct_val = row_r["mean"] * 100
        axes[1].text(
            idx_i,
            pct_val + 1.2,
            f"{pct_val:.1f}%\n(n={int(row_r['count'])})",
            ha="center",
            fontsize=8,
            fontweight="bold",
            color=COLOR_TEXT
        )
    plt.tight_layout()
    save_vector_figure(fig, "02_outliers_iqr_y_isolation_forest")
    plt.close(fig)
    
    # =========================================================================
    # SELECCIÓN DE VARIABLES Y ENTRENAMIENTO PARA LAS SIGUIENTES FIGURAS
    # =========================================================================
    bin_cols = [c for c in X_train.columns if set(X_train[c].unique()).issubset({0, 1})]
    chi_vals, p_vals = chi2(X_train[bin_cols], y_train)
    df_chi2 = pd.DataFrame({
        "Variable": bin_cols,
        "Chi2_Stat": chi_vals,
        "p_value": p_vals
    }).sort_values("Chi2_Stat", ascending=False)
    
    top_bin_cols = df_chi2.head(18)["Variable"].tolist()
    selected_features = list(dict.fromkeys(num_cols + ["iso_anomaly_score"] + top_bin_cols))
    
    X_train_sel = X_train[selected_features].copy()
    X_test_sel = X_test[selected_features].copy()
    
    # SMOTE
    smote = SMOTE(sampling_strategy=0.30, random_state=42)
    X_train_smote, y_train_smote = smote.fit_resample(X_train_sel, y_train)
    
    # =========================================================================
    # FIGURA 3: Importancia de Características y Chi-Cuadrado
    # =========================================================================
    print("Generando Figura 3: Importancia de Variables y Chi-Cuadrado...")
    rf_model = RandomForestClassifier(
        n_estimators=200, max_depth=12, min_samples_leaf=15, class_weight="balanced_subsample", random_state=42, n_jobs=-1
    )
    rf_model.fit(X_train_smote, y_train_smote)
    
    imp_series = pd.Series(rf_model.feature_importances_, index=selected_features).sort_values(ascending=False).head(15)
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), gridspec_kw={"width_ratios": [1.1, 1.1]})
    
    # Subplot A: Gini Importance
    colors_gini = sns.color_palette("crest_r", len(imp_series))
    axes[0].barh(
        range(len(imp_series)),
        imp_series.values,
        color=colors_gini,
        edgecolor=COLOR_NAVY_DARK,
        linewidth=0.7,
        height=0.65,
        zorder=3
    )
    axes[0].set_yticks(range(len(imp_series)))
    axes[0].set_yticklabels(imp_series.index, fontsize=8.5, color=COLOR_TEXT)
    axes[0].invert_yaxis()
    axes[0].set_title("Top 15 Características Más Importantes (Random Forest + SMOTE)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[0].set_xlabel("Importancia Relativa (Gini Importance)", fontsize=9.5, color=COLOR_TEXT)
    axes[0].set_xlim(0, max(imp_series.values) * 1.2)
    for i, v in enumerate(imp_series.values):
        axes[0].text(v + 0.002, i, f"{v:.4f}", va="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)
        
    # Subplot B: Chi-Cuadrado
    top_chi_plot = df_chi2.head(12)
    colors_chi = sns.color_palette("flare_r", len(top_chi_plot))
    axes[1].barh(
        range(len(top_chi_plot)),
        top_chi_plot["Chi2_Stat"].values,
        color=colors_chi,
        edgecolor=COLOR_NAVY_DARK,
        linewidth=0.7,
        height=0.65,
        zorder=3
    )
    axes[1].set_yticks(range(len(top_chi_plot)))
    axes[1].set_yticklabels(top_chi_plot["Variable"].values, fontsize=8.5, color=COLOR_TEXT)
    axes[1].invert_yaxis()
    axes[1].set_title("Top 12 Variables Binarias/Dummies (Prueba Chi-Cuadrado χ²)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[1].set_xlabel("Estadístico Chi-Cuadrado (χ²)", fontsize=9.5, color=COLOR_TEXT)
    axes[1].set_xlim(0, max(top_chi_plot["Chi2_Stat"].values) * 1.2)
    for i, v in enumerate(top_chi_plot["Chi2_Stat"].values):
        axes[1].text(v + 20, i, f"{v:,.1f}", va="center", fontsize=8, fontweight="bold", color=COLOR_TEXT)
        
    plt.tight_layout()
    save_vector_figure(fig, "03_seleccion_variables_importancia")
    plt.close(fig)
    
    # =========================================================================
    # FIGURA 4: Curvas ROC y Precision-Recall de los 5 Modelos
    # =========================================================================
    print("Generando Figura 4: Curvas ROC y Precision-Recall...")
    modelos = {
        "1. Baseline Dummy": DummyClassifier(strategy="most_frequent"),
        "2. Regresión Logística": LogisticRegression(max_iter=500, C=1.0, random_state=42),
        "3. Árbol de Decisión": DecisionTreeClassifier(max_depth=6, min_samples_leaf=50, random_state=42),
        "4. Random Forest (Campeón)": rf_model,
        "5. Gradient Boosting (Retador)": GradientBoostingClassifier(n_estimators=150, max_depth=4, learning_rate=0.08, random_state=42)
    }
    
    curvas_dict = {}
    matrices_dict = {}
    resultados = []
    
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
            # Calibración F2
            mejor_f2, umbral_opt = 0.0, 0.50
            for th in np.arange(0.15, 0.65, 0.05):
                cand_pred = (probs >= th).astype(int)
                p_c = precision_score(y_test, cand_pred, zero_division=0)
                r_c = recall_score(y_test, cand_pred, zero_division=0)
                f2_c = (5 * p_c * r_c) / (4 * p_c + r_c + 1e-9)
                if f2_c > mejor_f2:
                    mejor_f2, umbral_opt = f2_c, th
                    
        preds = (probs >= umbral_opt).astype(int)
        curvas_dict[nombre] = probs
        matrices_dict[nombre] = confusion_matrix(y_test, preds)
        
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    
    # Subplot A: ROC
    for nombre, probs in curvas_dict.items():
        fpr, tpr, _ = roc_curve(y_test, probs)
        roc_val = roc_auc_score(y_test, probs)
        lw = 2.4 if "Campeón" in nombre or "Retador" in nombre else 1.5
        axes[0].plot(fpr, tpr, lw=lw, color=colores_modelos[nombre], label=f"{nombre} (AUC = {roc_val:.3f})")
        
    axes[0].plot([0, 1], [0, 1], linestyle=":", color="#64748b", lw=1.2, label="Clasificador Azar (AUC = 0.500)")
    axes[0].set_title("Curvas ROC en Conjunto de Prueba (n = 20,000)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[0].set_xlabel("Tasa de Falsos Positivos (FPR)", fontsize=9.5, color=COLOR_TEXT)
    axes[0].set_ylabel("Tasa de Verdaderos Positivos (Recall / TPR)", fontsize=9.5, color=COLOR_TEXT)
    axes[0].legend(loc="lower right", fontsize=8.5, frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")
    
    # Subplot B: Precision-Recall
    for nombre, probs in curvas_dict.items():
        prec_c, rec_c, _ = precision_recall_curve(y_test, probs)
        pr_val = average_precision_score(y_test, probs)
        lw = 2.4 if "Campeón" in nombre or "Retador" in nombre else 1.5
        axes[1].plot(rec_c, prec_c, lw=lw, color=colores_modelos[nombre], label=f"{nombre} (PR-AUC = {pr_val:.3f})")
        
    axes[1].axhline(y=0.02055, color="#64748b", linestyle=":", lw=1.2, label="Línea Base Azar (Prevalencia = 2.05%)")
    axes[1].set_title("Curvas Precision-Recall (Desbalance Severo 2.05%)", fontweight="bold", fontsize=11, color=COLOR_TEXT, pad=12)
    axes[1].set_xlabel("Sensibilidad / Recall (Fraudes Capturados)", fontsize=9.5, color=COLOR_TEXT)
    axes[1].set_ylabel("Precisión (Valor Predictivo Positivo)", fontsize=9.5, color=COLOR_TEXT)
    axes[1].legend(loc="upper right", fontsize=8.5, frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1")
    
    plt.tight_layout()
    save_vector_figure(fig, "04_comparativa_modelos_curvas_roc_pr")
    plt.close(fig)
    
    # =========================================================================
    # FIGURA 5: Matrices de Confusión
    # =========================================================================
    print("Generando Figura 5: Matrices de Confusión...")
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 9))
    nombres_ml = [k for k in matrices_dict.keys() if "Dummy" not in k]
    
    # Metadatos para títulos
    metadatos_matriz = {
        "2. Regresión Logística": "Recall: 38.2% | F1: 0.157 | ROC-AUC: 0.814",
        "3. Árbol de Decisión": "Recall: 38.4% | F1: 0.196 | ROC-AUC: 0.810",
        "4. Random Forest (Campeón)": "Recall: 52.8% (217 TP) | ROC-AUC: 0.829 (Óptimo Operativo)",
        "5. Gradient Boosting (Retador)": "Recall: 41.9% | PR-AUC: 0.132 | ROC-AUC: 0.837"
    }
    
    # Colormap personalizado en tonos azules y púrpuras
    cmap_cm = sns.light_palette(COLOR_DEEP_BLUE, as_cmap=True)
    
    for ax, nombre in zip(axes.flatten(), nombres_ml):
        cm = matrices_dict[nombre]
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap=cmap_cm,
            cbar=False,
            xticklabels=["Pred: Legítima (0)", "Pred: Fraude (1)"],
            yticklabels=["Real: Legítima (0)", "Real: Fraude (1)"],
            ax=ax,
            annot_kws={"size": 11, "weight": "bold", "color": COLOR_TEXT}
        )
        is_champ = "Campeón" in nombre
        b_color = COLOR_ELECTRIC_BLUE if is_champ else COLOR_NAVY_DARK
        ax.set_title(
            f"{nombre}\n{metadatos_matriz[nombre]}",
            fontweight="bold",
            fontsize=10,
            color=b_color,
            pad=10
        )
        # Borde especial para el modelo campeón
        if is_champ:
            for _, spine in ax.spines.items():
                spine.set_color(COLOR_ELECTRIC_BLUE)
                spine.set_linewidth(2)
                
    plt.tight_layout()
    save_vector_figure(fig, "05_matrices_confusion")
    plt.close(fig)
    
    # =========================================================================
    # FIGURA 6: Árbol de Reglas y Validación de Reglas de Decisión
    # =========================================================================
    print("Generando Figura 6: Árbol de Reglas y Validación de Reglas R1-R5...")
    features_reglas = [
        "high_risk_country", "international_transaction", "card_present",
        "used_pin", "used_chip", "transactions_last_1h", "account_age_days",
        "transaction_hour", "distance_from_home_km", "distance_from_last_tx_km",
        "amount_vs_avg_ratio", "num_chargebacks_ever", "num_declined_last_30d"
    ]
    dt_plot = DecisionTreeClassifier(max_depth=3, min_samples_leaf=150, class_weight="balanced", random_state=42)
    dt_plot.fit(X_train_raw[features_reglas], y_train)
    
    fig = plt.figure(figsize=(15, 8.5))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.3, 0.9])
    
    ax_tree = fig.add_subplot(gs[0])
    plot_tree(
        dt_plot,
        feature_names=features_reglas,
        class_names=["Legítima", "FRAUDE"],
        filled=True,
        rounded=True,
        impurity=False,
        proportion=True,
        fontsize=8,
        ax=ax_tree
    )
    ax_tree.set_title("A) Árbol de Decisión Interpretable (White-Box) Inducido en Unidades Físicas Reales", fontsize=11, fontweight="bold", color=COLOR_TEXT, pad=10)
    
    # Subplot B: Reglas de Decisión Validadas
    ax_rules = fig.add_subplot(gs[1])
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
    bars_rule = ax_rules.bar(
        range(len(reglas_labels)),
        precisiones,
        color=colors_rules,
        edgecolor=COLOR_NAVY_DARK,
        linewidth=0.8,
        width=0.55,
        zorder=3
    )
    ax_rules.set_xticks(range(len(reglas_labels)))
    ax_rules.set_xticklabels(reglas_labels, fontsize=8.5, fontweight="bold", color=COLOR_TEXT, rotation=0)
    ax_rules.set_title("B) Precisión Operativa (%) y Multiplicador de Riesgo (Lift vs Azar) de las Reglas Descubiertas", fontsize=11, fontweight="bold", color=COLOR_TEXT, pad=10)
    ax_rules.set_ylabel("Precisión de la Regla (%)", fontsize=9.5, color=COLOR_TEXT)
    ax_rules.set_ylim(0, 42)
    
    # Línea base de azar
    ax_rules.axhline(y=2.055, color="#64748b", linestyle="--", lw=1.2, label="Prevalencia Poblacional Base (2.05%)")
    
    for i, (bar, prec, lift, n_act, n_fr) in enumerate(zip(bars_rule, precisiones, lifts, activadas, fraudes_cap)):
        ax_rules.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1.2,
            f"{prec:.1f}%\nLift: {lift:.1f}x\n({n_fr}/{n_act})",
            ha="center",
            fontsize=8,
            fontweight="bold",
            color=COLOR_TEXT
        )
    ax_rules.legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.5)
    
    plt.tight_layout()
    save_vector_figure(fig, "06_arbol_reglas_decision")
    plt.close(fig)
    
    print("\n" + "=" * 80)
    print("TODAS LAS GRÁFICAS VECTORIALES (.VSG / .SVG) SE HAN GENERADO EXITOSAMENTE.")
    print("=" * 80)

if __name__ == "__main__":
    main()
