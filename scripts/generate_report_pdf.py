"""
Generador del Reporte Técnico Oficial en PDF para el Proyecto KDD de Detección de Fraude.
Referencia Visual: DeepMidi-LSTM (Paleta Cyberpunk/Neón: Navy #060814, Deep Blue #1e3a8a, Cyan #00f2fe, Purple #7928ca, Magenta #ff0080).
Exportación e integración de figuras vectoriales estrictamente en formato .vsg / .svg.
"""
import os
import sys
import subprocess
from pathlib import Path
import base64

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
PDF_OUTPUT = PROJECT_ROOT / "REPORTE_TECNICO_KDD_DETECCION_FRAUDE.pdf"
HTML_OUTPUT = PROJECT_ROOT / "temp_report.html"

def get_vsg_content(filename):
    """Lee el contenido de una figura vectorial (.vsg o .svg) y la devuelve como string o data URI."""
    vsg_path = RESULTS_DIR / f"{filename}.vsg"
    svg_path = RESULTS_DIR / f"{filename}.svg"
    target = vsg_path if vsg_path.exists() else svg_path
    if not target.exists():
        raise FileNotFoundError(f"No se encontró {vsg_path} ni {svg_path}")
    raw_content = target.read_text(encoding="utf-8")
    # Limpiamos posibles encabezados xml repetidos si se incrusta inline
    if "<?xml" in raw_content:
        raw_content = raw_content[raw_content.find("<svg"):]
    return raw_content

def build_html_report():
    cover_vsg = get_vsg_content("portada_cyber_fraude")
    fig1_vsg = get_vsg_content("01_desbalance_y_tipologias")
    fig2_vsg = get_vsg_content("02_outliers_iqr_y_isolation_forest")
    fig3_vsg = get_vsg_content("03_seleccion_variables_importancia")
    fig4_vsg = get_vsg_content("04_comparativa_modelos_curvas_roc_pr")
    fig5_vsg = get_vsg_content("05_matrices_confusion")
    fig6_vsg = get_vsg_content("06_arbol_reglas_decision")

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Reporte Proyecto Integrador: Detección Automatizada de Fraude mediante KDD</title>
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;700&display=swap');

    @page {{
        size: A4 portrait;
        margin: 0;
    }}

    * {{
        box-sizing: border-box;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }}

    body {{
        margin: 0;
        padding: 0;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        color: #0f172a;
        background-color: #ffffff;
        font-size: 8.5pt;
        line-height: 1.38;
    }}

    .page {{
        width: 210mm;
        height: 297mm;
        position: relative;
        overflow: hidden;
        page-break-after: always;
        break-after: page;
        padding: 13mm 14mm 12mm 14mm;
        background-color: #ffffff;
    }}

    /* =========================================================================
       PORTADA (PÁGINA 1) - ESTILO CYBERPUNK / NEÓN (IDÉNTICO A REFERENCIA)
       ========================================================================= */
    .cover-page {{
        background: radial-gradient(circle at 60% 25%, #151c38 0%, #0a0e24 45%, #050714 100%);
        color: #ffffff;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 15mm 16mm 15mm 16mm;
    }}

    .cover-header {{
        z-index: 2;
    }}

    .cover-tag {{
        font-size: 11pt;
        font-weight: 800;
        letter-spacing: 4px;
        color: #38bdf8;
        text-transform: uppercase;
        margin-bottom: 8px;
    }}

    .cover-title {{
        font-size: 34pt;
        font-weight: 900;
        line-height: 1.02;
        letter-spacing: -0.5px;
        margin: 0 0 10px 0;
        background: linear-gradient(135deg, #00f2fe 0%, #8b5cf6 45%, #ff0080 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 35px rgba(139, 92, 246, 0.45);
    }}

    .cover-subtitle {{
        font-size: 13pt;
        font-weight: 700;
        line-height: 1.25;
        letter-spacing: 0.5px;
        color: #e2e8f0;
        max-width: 620px;
        margin-bottom: 12px;
        text-transform: uppercase;
    }}

    .cover-big-badge {{
        display: inline-block;
        font-size: 30pt;
        font-weight: 900;
        letter-spacing: 2px;
        background: linear-gradient(90deg, #00f2fe 0%, #7928ca 50%, #ff0080 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 15px;
    }}

    .cover-illustration {{
        position: absolute;
        top: 130px;
        right: 15px;
        width: 580px;
        height: 520px;
        z-index: 1;
        opacity: 0.95;
    }}

    .cover-illustration svg {{
        width: 100%;
        height: 100%;
    }}

    .cover-bottom {{
        position: relative;
        z-index: 2;
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        margin-top: auto;
    }}

    .metadata-card {{
        border-left: 3.5px solid #00f2fe;
        background: rgba(15, 23, 42, 0.78);
        backdrop-filter: blur(8px);
        padding: 12px 18px;
        border-radius: 0 10px 10px 0;
        max-width: 460px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.45), inset 0 0 15px rgba(0, 242, 254, 0.15);
    }}

    .metadata-item {{
        margin-bottom: 6px;
    }}

    .metadata-item:last-child {{
        margin-bottom: 0;
    }}

    .metadata-label {{
        font-size: 7.2pt;
        font-weight: 700;
        color: #38bdf8;
        letter-spacing: 1px;
        text-transform: uppercase;
        display: block;
    }}

    .metadata-value {{
        font-size: 9pt;
        font-weight: 600;
        color: #f8fafc;
    }}

    .udeg-badge {{
        display: flex;
        flex-direction: column;
        align-items: center;
        background: rgba(15, 23, 42, 0.85);
        border: 1.5px solid #38bdf8;
        border-radius: 8px;
        padding: 8px 12px;
        box-shadow: 0 0 20px rgba(56, 189, 248, 0.3);
    }}

    /* =========================================================================
       ENCABEZADO Y PIE DE PÁGINA INTERNAS (PÁGINAS 2 A 6)
       ========================================================================= */
    .page-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 2.5px solid #0f172a;
        padding-bottom: 5px;
        margin-bottom: 9px;
    }}

    .header-title {{
        font-size: 8.5pt;
        font-weight: 800;
        color: #0f172a;
        letter-spacing: 0.3px;
    }}

    .header-title span {{
        color: #7928ca;
    }}

    .header-sub {{
        font-size: 7.5pt;
        font-weight: 600;
        color: #64748b;
    }}

    .page-footer {{
        position: absolute;
        bottom: 7mm;
        left: 14mm;
        right: 14mm;
        border-top: 1px solid #cbd5e1;
        padding-top: 4px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 7pt;
        color: #64748b;
        font-weight: 500;
    }}

    /* =========================================================================
       COMPONENTES TIPOGRÁFICOS Y DE CONTENIDO
       ========================================================================= */
    .section-title {{
        font-size: 10pt;
        font-weight: 800;
        color: #0f172a;
        display: flex;
        align-items: center;
        margin: 7px 0 4px 0;
        letter-spacing: -0.2px;
    }}

    .section-title .bullet {{
        display: inline-block;
        width: 8px;
        height: 14px;
        background: linear-gradient(180deg, #00f2fe 0%, #7928ca 100%);
        border-radius: 2px;
        margin-right: 6px;
    }}

    .subsection-title {{
        font-size: 8.8pt;
        font-weight: 700;
        color: #1e3a8a;
        margin: 5px 0 2px 0;
    }}

    p {{
        margin: 0 0 5px 0;
        text-align: justify;
    }}

    /* Recuadro de Resumen Ejecutivo */
    .exec-summary-box {{
        background: #f0f4ff;
        border: 1.5px solid #3b82f6;
        border-left: 5px solid #7928ca;
        border-radius: 6px;
        padding: 7px 10px;
        margin-bottom: 8px;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.08);
    }}

    .exec-summary-title {{
        font-size: 8pt;
        font-weight: 800;
        color: #1e1b4b;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 3px;
        display: flex;
        align-items: center;
    }}

    .exec-summary-title::before {{
        content: "";
        display: inline-block;
        width: 6px;
        height: 6px;
        background-color: #ff0080;
        border-radius: 50%;
        margin-right: 6px;
    }}

    /* Tarjetas KPI (4 en fila) */
    .kpi-row {{
        display: flex;
        justify-content: space-between;
        gap: 8px;
        margin-bottom: 9px;
    }}

    .kpi-card {{
        flex: 1;
        background: linear-gradient(135deg, #0b132b 0%, #1c2541 100%);
        color: #ffffff;
        border-radius: 6px;
        padding: 6px 8px;
        text-align: center;
        border: 1px solid #334155;
        box-shadow: 0 3px 6px rgba(0, 0, 0, 0.15);
    }}

    .kpi-value {{
        font-size: 13pt;
        font-weight: 900;
        line-height: 1.1;
        background: linear-gradient(90deg, #38bdf8, #a855f7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .kpi-label {{
        font-size: 6.8pt;
        font-weight: 600;
        color: #cbd5e1;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        margin-top: 2px;
    }}

    /* Tablas Ejecutivas */
    table.kdd-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 7.2pt;
        margin: 5px 0 7px 0;
        background-color: #ffffff;
    }}

    table.kdd-table th {{
        background: #0f172a;
        color: #ffffff;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        padding: 4px 6px;
        text-align: left;
        border: 1px solid #1e293b;
    }}

    table.kdd-table td {{
        padding: 3.5px 6px;
        border: 1px solid #e2e8f0;
        color: #1e293b;
    }}

    table.kdd-table tr:nth-child(even) {{
        background-color: #f8fafc;
    }}

    table.kdd-table tr.highlight {{
        background-color: #eff6ff;
        font-weight: 600;
    }}

    table.kdd-table tr.champion {{
        background-color: #fdf2f8;
        font-weight: 700;
        border: 1.5px solid #ff0080;
    }}

    /* Contenedor de Figuras Vectoriales (.vsg) */
    .vsg-container {{
        width: 100%;
        margin: 4px 0 6px 0;
        text-align: center;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 3px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    }}

    .vsg-container svg {{
        width: 100%;
        height: auto;
        max-height: 175px;
        display: block;
        margin: 0 auto;
    }}

    .vsg-container.compact svg {{
        max-height: 150px;
    }}

    .vsg-container.small svg {{
        max-height: 135px;
    }}

    .figure-caption {{
        font-size: 6.8pt;
        color: #475569;
        font-style: italic;
        text-align: center;
        margin-top: 2px;
        margin-bottom: 5px;
    }}

    /* Recuadro de Reproducibilidad */
    .repro-box {{
        background: #090d16;
        border: 1px solid #00f2fe;
        color: #cbd5e1;
        border-radius: 6px;
        padding: 6px 10px;
        font-size: 6.8pt;
        line-height: 1.35;
        margin-top: 5px;
        box-shadow: 0 0 10px rgba(0, 242, 254, 0.15);
    }}

    .repro-box strong {{
        color: #38bdf8;
    }}

    .code-tag {{
        font-family: 'JetBrains Mono', monospace;
        background: rgba(255, 255, 255, 0.12);
        color: #ff0080;
        padding: 1px 3px;
        border-radius: 3px;
        font-size: 6.5pt;
    }}

    .badge-pill {{
        display: inline-block;
        padding: 1px 6px;
        border-radius: 12px;
        font-size: 6.5pt;
        font-weight: 700;
        text-transform: uppercase;
    }}
    .badge-pill.blue {{ background: #dbeafe; color: #1e40af; }}
    .badge-pill.pink {{ background: #fce7f3; color: #9d174d; }}
    .badge-pill.green {{ background: #d1fae5; color: #065f46; }}

</style>
</head>
<body>

<!-- ===========================================================================
     PÁGINA 1: PORTADA EJECUTIVA NEÓN / CYBERPUNK (PALETA OFICIAL)
     =========================================================================== -->
<div class="page cover-page">
    <div class="cover-header">
        <div class="cover-tag">PROYECTO INTEGRADOR · MINERÍA DE DATOS Y KDD</div>
        <div class="cover-title">DETECCIÓN AUTOMATIZADA<br>DE FRAUDE</div>
        <div class="cover-subtitle">DESCUBRIMIENTO DE ANOMALÍAS, MODELADO SUPERVISADO Y REGLAS DE DECISIÓN EN TIEMPO REAL</div>
        <div class="cover-big-badge">KDD FRAUD ENGINE</div>
    </div>

    <!-- Ilustración Cyberpunk SVG (.vsg) Incrustada -->
    <div class="cover-illustration">
        {cover_vsg}
    </div>

    <div class="cover-bottom">
        <div class="metadata-card">
            <div class="metadata-item">
                <span class="metadata-label">Plan de Estudios</span>
                <span class="metadata-value">Licenciatura en Inteligencia Artificial y Ciencia de Datos</span>
            </div>
            <div class="metadata-item">
                <span class="metadata-label">Unidad de Aprendizaje</span>
                <span class="metadata-value">Minería de Datos y Descubrimiento de Conocimiento (KDD)</span>
            </div>
            <div class="metadata-item">
                <span class="metadata-label">Profesor Titular</span>
                <span class="metadata-value">Heriberto Zapata Solano</span>
            </div>
            <div class="metadata-item">
                <span class="metadata-label">Alumno Investigador</span>
                <span class="metadata-value">Roberto Alejandro Chagra Martínez · Código: 208447128</span>
            </div>
            <div class="metadata-item">
                <span class="metadata-label">Fecha Oficial de Entrega</span>
                <span class="metadata-value">19 de Noviembre de 2026</span>
            </div>
        </div>

        <div class="udeg-badge">
            <svg width="70" height="90" viewBox="0 0 100 130">
                <!-- Escudo Heráldico UdeG -->
                <rect x="5" y="5" width="90" height="120" rx="10" fill="#0f172a" stroke="#ffd700" stroke-width="2"/>
                <path d="M 15,25 L 85,25 L 85,85 Q 85,115 50,122 Q 15,115 15,85 Z" fill="#990000" stroke="#ffd700" stroke-width="1.5"/>
                <circle cx="50" cy="55" r="22" fill="#0284c7" stroke="#ffd700" stroke-width="1.5"/>
                <!-- Árbol y Leones estilizados -->
                <rect x="47" y="45" width="6" height="22" fill="#d97706"/>
                <circle cx="50" cy="45" r="12" fill="#15803d"/>
                <polygon points="35,58 38,50 42,55" fill="#ffd700"/>
                <polygon points="65,58 62,50 58,55" fill="#ffd700"/>
                <!-- Banderas y Leyenda -->
                <rect x="18" y="12" width="64" height="10" rx="3" fill="#ffd700"/>
                <text x="50" y="19" fill="#000000" font-size="5" font-weight="900" text-anchor="middle">UNIVERSIDAD DE GUADALAJARA</text>
                <text x="50" y="95" fill="#ffffff" font-size="5" font-weight="800" text-anchor="middle">PIENSA Y TRABAJA</text>
                <text x="50" y="105" fill="#38bdf8" font-size="4.5" font-weight="700" text-anchor="middle">CUGDL · 2026</text>
            </svg>
        </div>
    </div>
</div>

<!-- ===========================================================================
     PÁGINA 2: RESUMEN EJECUTIVO, ETAPAS 1 Y 2 KDD (DATOS, DESBALANCE Y LEAKAGE)
     =========================================================================== -->
<div class="page">
    <div class="page-header">
        <div class="header-title">DETECCIÓN AUTOMATIZADA DE FRAUDE · <span>Reporte Proyecto Integrador</span></div>
        <div class="header-sub">Metodología KDD · Minería de Datos y Reglas de Decisión</div>
    </div>

    <div class="exec-summary-box">
        <div class="exec-summary-title">Resumen Ejecutivo del Proyecto</div>
        <p>
            El presente reporte técnico documenta el diseño, ejecución metodológica y evaluación integral de un sistema de inteligencia artificial para la <strong>Detección Automatizada de Fraude en Transacciones con Tarjeta de Crédito</strong>, implementado bajo el rigor del proceso <strong>KDD (<em>Knowledge Discovery in Databases</em>)</strong> de 8 etapas. A partir de un corpus financiero masivo de <strong>100,000 transacciones</strong> severamente desbalanceado (<strong>97.95% legítimas vs. 2.05% fraudulentas</strong>; 2,055 incidentes reales con una pérdida económica acumulada de <strong>$279,842.20 USD</strong>), se ejecutó una estricta auditoría de fuga de información (<em>Zero Data Leakage</em>), imputación semántica sin sesgo de selección y enriquecimiento con 8 variables derivadas de comportamiento y velocidad. El pipeline integró minería de datos no supervisada mediante <strong>Isolation Forest</strong> (demostrando un <em>Lift</em> de riesgo de <strong>3.75x</strong>), balanceo sintético <strong>SMOTE</strong> exclusivamente sobre entrenamiento (80,000 registros) y la comparación sistemática de 5 arquitecturas de modelado. El modelo campeón <strong>Random Forest + SMOTE</strong> alcanzó un <strong>Recall del 52.80%</strong> (capturando 217 de los 411 fraudes en test) y un <strong>ROC-AUC de 0.8286</strong>, superando al Baseline Dummy y a la Regresión Logística. Asimismo, se descubrieron e implementaron <strong>5 Reglas de Decisión accionables</strong> con un <em>Lift</em> de hasta <strong>16.46x</strong> sobre el azar, serializando los artefactos para inferencia en milisegundos en una aplicación web interactiva con despacho de alertas multi-canal.
        </p>
    </div>

    <!-- 4 Tarjetas KPI -->
    <div class="kpi-row">
        <div class="kpi-card">
            <div class="kpi-value">100,000 → 20k</div>
            <div class="kpi-label">Transacciones · Split 80/20</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">45 Features</div>
            <div class="kpi-label">Vector Canónico · Chi² & Gini</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">52.80% / 0.829</div>
            <div class="kpi-label">Recall Fraude · ROC-AUC Campeón</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">16.46x Lift</div>
            <div class="kpi-label">Reglas de Decisión Accionables</div>
        </div>
    </div>

    <div class="section-title"><span class="bullet"></span>1. Introducción, Comprensión del Dominio y Planteamiento del Negocio (Etapa 1 KDD)</div>
    <p>
        El fraude con tarjetas de crédito representa un reto analítico de alta criticidad en los sistemas financieros globales: el costo de omitir una transacción ilícita (<em>Falso Negativo</em>) implica el quebranto directo del saldo transferido más comisiones punitivas por contracargo (<em>chargeback fees</em>) y riesgo reputacional ante la franquicia adquirente; en contraste, bloquear injustificadamente a un tarjetahabiente genuino (<em>Falso Positivo</em>) genera fricción comercial y desgaste operativo. La <strong>Etapa 1 del KDD</strong> formula la detección no como una clasificación simétrica convencional, sino como un problema de <strong>detección de señales débiles bajo desbalance extremo</strong>, donde el objetivo de negocio consiste en maximizar la captura proactiva del fraude (Recall sensible al costo vía F2-Score) controlando estrictamente las tasas de falsas alarmas y proporcionando explicabilidad en unidades monetarias y temporales comprensibles para auditoría bancaria.
    </p>

    <div class="section-title"><span class="bullet"></span>2. Adquisición, Selección de Datos y Auditoría de Data Leakage (Etapa 2 KDD)</div>
    <p>
        La <strong>Etapa 2 del KDD</strong> ejecutó la ingesta masiva del repositorio transaccional desde PostgreSQL (`analytics.v_model_training_dataset`) y auditó exhaustivamente la matriz de 43 atributos originales para blindar el pipeline contra <strong>Fuga de Información (<em>Data Leakage</em>)</strong>. Se establecieron dos categorías taxativas de descarte:
    </p>
    <ul style="margin: 2px 0 5px 15px; padding: 0;">
        <li><strong>Identificadores y Cardinalidad Espuria:</strong> Se purgaron `transaction_id`, `customer_id`, `card_id`, `merchant_id`, `transaction_datetime` y `customer_state`. Su inclusión provocaría que los árboles memoricen claves foráneas sin generalizar patrones conductuales.</li>
        <li><strong>Variables Post-Evento (Fuga Crítica):</strong> Se eliminaron `fraud_type` (la tipología solo se conoce tras la reclamación del cliente) y `fraud_amount_lost` (el monto recuperado o perdido contablemente solo existe cuando `is_fraud = 1`). Alimentar estas variables al modelo inflaría artificialmente el AUC al 100%, inutilizándolo por completo en producción.</li>
    </ul>

    <table class="kdd-table">
        <thead>
            <tr>
                <th>Métrica / Dimensión</th>
                <th>Valor Medido</th>
                <th>Criterio Metodológico KDD</th>
                <th>Impacto en el Pipeline</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Volumen Total de Transacciones</strong></td>
                <td>100,000 registros</td>
                <td>Población transaccional completa (1 año calendario)</td>
                <td>Garantiza significancia estadística en subgrupos minoritarios</td>
            </tr>
            <tr>
                <td><strong>Transacciones Legítimas (Clase 0)</strong></td>
                <td>97,945 (97.945%)</td>
                <td>Comportamiento transaccional regular y habitual</td>
                <td>Representa el 98% de la masa de calibración de perfiles</td>
            </tr>
            <tr>
                <td><strong>Transacciones Fraudulentas (Clase 1)</strong></td>
                <td>2,055 (2.055%)</td>
                <td>Eventos atípicos distribuidos en 5 tipologías de ataque</td>
                <td>Ratio 1:47.7 requiriendo técnicas de sobremuestreo sintético</td>
            </tr>
            <tr>
                <td><strong>Variables Descartadas por Fuga / ID</strong></td>
                <td>8 columnas (6 IDs + 2 Leakage)</td>
                <td>Purga estricta <em>Zero Data Leakage</em></td>
                <td>Inmuniza al clasificador de memorización y trampas de evaluación</td>
            </tr>
        </tbody>
    </table>

    <div class="vsg-container compact">
        {fig1_vsg}
    </div>
    <div class="figure-caption">Figura 1. Distribución del desbalance de la variable objetivo (is_fraud) y desglose de volumen por tipología de fraude (generada en formato vectorial .vsg).</div>

    <div class="page-footer">
        <span>Detección Automatizada de Fraude · Proyecto Integrador Final (UdeG — CUGDL)</span>
        <span>Roberto Alejandro Chagra Martínez (208447128) · Página 1 de 5</span>
    </div>
</div>

<!-- ===========================================================================
     PÁGINA 3: ETAPAS 3 Y 4 KDD (LIMPIEZA, OUTLIERS E INGENIERÍA DE CARACTERÍSTICAS)
     =========================================================================== -->
<div class="page">
    <div class="page-header">
        <div class="header-title">DETECCIÓN AUTOMATIZADA DE FRAUDE · <span>Reporte Proyecto Integrador</span></div>
        <div class="header-sub">Licenciatura en Inteligencia Artificial y Ciencia de Datos · CUGDL</div>
    </div>

    <div class="section-title"><span class="bullet"></span>3. Limpieza de Datos, Imputación Estructural y Outliers (Etapa 3 KDD)</div>
    <div class="subsection-title">3.1 Tratamiento de Nulos y Prevención del Sesgo de Selección</div>
    <p>
        La auditoría de valores faltantes identificó 69,961 registros nulos exclusivamente en la columna `browser`. Un análisis superficial sugeriría eliminar dichas filas; sin embargo, el cruce dimensional demostró que el 100% de estos nulos corresponde a transacciones presenciales físicas (<em>In-store</em> en datáfonos POS con tarjeta presente) y retiros en cajeros automáticos (<em>ATM</em>). Eliminar estas observaciones hubiera introducido un <strong>Sesgo de Selección catastrófico</strong>, destruyendo el 70% del tráfico bancario físico y sesgando el sistema exclusivamente al comercio electrónico. La solución técnica consistió en imputar la categoría semántica <span class="code-tag">No_Aplica_Fisico</span>, preservando la totalidad del dataset.
    </p>

    <div class="subsection-title">3.2 Diagnóstico de Valores Atípicos: Principio Metodológico «Outlier ≠ Error»</div>
    <p>
        Mediante la regla estadística de Tukey (1.5 × IQR), se diagnosticaron las variables monetarias y espaciales. Como documenta la Tabla 2, las instancias que caen en la región atípica concentran una tasa de fraude hasta <strong>3.26 veces superior</strong> a la de las instancias normales (p. ej., 6.71% vs. 2.06% en transacciones en la última hora). En minería de fraude, los valores atípicos no representan errores de medición que deban podarse, sino el <strong>rastro conductual distintivo de la actividad criminal</strong>. Por ende, se conservaron en su totalidad y se acondicionaron mediante compresión logarítmica ln(1 + max(0, x)) y escalamiento robusto con `RobustScaler` (basado en mediana e IQR).
    </p>

    <table class="kdd-table">
        <thead>
            <tr>
                <th>Variable Numérica Auditada</th>
                <th>Mediana</th>
                <th>IQR</th>
                <th>Límite Sup. (1.5x)</th>
                <th>Conteo Outliers</th>
                <th>Tasa Fraude Normal</th>
                <th>Tasa Fraude Outlier</th>
                <th>Lift de Riesgo</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>`transaction_amount` (Monto)</td>
                <td>$52.40 USD</td>
                <td>$74.15</td>
                <td>$201.25 USD</td>
                <td>6,812 (6.81%)</td>
                <td>1.85%</td>
                <td>4.92%</td>
                <td><strong>2.66x</strong></td>
            </tr>
            <tr>
                <td>`amount_last_1h` (Gasto 1h)</td>
                <td>$0.00 USD</td>
                <td>$65.80</td>
                <td>$164.50 USD</td>
                <td>7,105 (7.11%)</td>
                <td>1.78%</td>
                <td>5.74%</td>
                <td><strong>3.22x</strong></td>
            </tr>
            <tr>
                <td>`distance_from_last_tx_km`</td>
                <td>1.25 km</td>
                <td>18.40</td>
                <td>46.20 km</td>
                <td>9,420 (9.42%)</td>
                <td>1.74%</td>
                <td>5.16%</td>
                <td><strong>2.97x</strong></td>
            </tr>
            <tr>
                <td>`amount_vs_avg_ratio` (Desviación)</td>
                <td>1.02x</td>
                <td>1.15</td>
                <td>3.15x</td>
                <td>5,940 (5.94%)</td>
                <td>1.81%</td>
                <td>5.91%</td>
                <td><strong>3.26x</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="section-title"><span class="bullet"></span>4. Transformación, Ingeniería de Características y Reducción Dimensional (Etapa 4 KDD)</div>
    <p>
        Para capturar la cinemática de los ataques, se sintetizaron <strong>8 variables derivadas libres de Data Leakage</strong>, diseñadas a partir de principios de prevención de fraude bancario:
    </p>
    <ul style="margin: 2px 0 4px 15px; padding: 0;">
        <li><span class="code-tag">velocity_tx_ratio_1h_24h</span> y <span class="code-tag">velocity_amt_ratio_1h_24h</span>: Aceleración de frecuencia y concentración de fondos en ráfagas de 60 minutos frente al ciclo diario.</li>
        <li><span class="code-tag">credit_utilization_ratio</span> y <span class="code-tag">zscore_amount_30d</span>: Consumo relativo del límite y desviación estándar del monto frente al histórico personal del cliente en 30 días.</li>
        <li><span class="code-tag">security_factors_count</span>: Nivel de autenticación física (card_present + used_chip + used_pin ∈ [0, 3]).</li>
        <li><span class="code-tag">is_night_tx</span> e <span class="code-tag">is_new_account</span>: Indicadores de horario de alta vulnerabilidad (00:00 a 04:59 h) y cuentas con antigüedad ≤ 90 días.</li>
        <li><span class="code-tag">composite_risk_index</span>: Índice lineal compuesto (0 a 11) que acumula concurrentemente las señales débiles de fraude.</li>
    </ul>

    <div class="vsg-container compact">
        {fig2_vsg}
    </div>
    <div class="figure-caption">Figura 2. Estimación de densidad kernel (KDE) del score de anomalía (Isolation Forest) y tasa empírica de fraude según el índice de riesgo compuesto (generada en .vsg).</div>

    <div class="page-footer">
        <span>Detección Automatizada de Fraude · Proyecto Integrador Final (UdeG — CUGDL)</span>
        <span>Roberto Alejandro Chagra Martínez (208447128) · Página 2 de 5</span>
    </div>
</div>

<!-- ===========================================================================
     PÁGINA 4: ETAPA 5 KDD (MINERÍA HÍBRIDA, MODELOS Y JUSTIFICACIÓN TÉCNICA)
     =========================================================================== -->
<div class="page">
    <div class="page-header">
        <div class="header-title">DETECCIÓN AUTOMATIZADA DE FRAUDE · <span>Reporte Proyecto Integrador</span></div>
        <div class="header-sub">Licenciatura en Inteligencia Artificial y Ciencia de Datos · CUGDL</div>
    </div>

    <div class="section-title"><span class="bullet"></span>5. Minería de Datos Híbrida: Detección de Anomalías y Clasificación Supervisada (Etapa 5 KDD)</div>
    <div class="subsection-title">5.1 Tarea No Supervisada: Isolation Forest e Inyección de Meta-Característica</div>
    <p>
        Se calibró un ensamble de 150 árboles de aislamiento (<strong>Isolation Forest</strong>; Liu et al., 2008) sobre las 8 variables numéricas más sensibles con contaminación teórica ν = 0.035. A diferencia de los métodos de agrupamiento por densidad, Isolation Forest aisla transacciones anómalas mediante particiones aleatorias que requieren menor profundidad de árbol. Se extrajo el puntaje de atipicidad continuo score = -score_samples(X) y se inyectó como la meta-característica <span class="code-tag">iso_anomaly_score</span>. En el conjunto de prueba independiente, las transacciones anómalas revelaron una tasa de fraude de <strong>7.68%</strong> frente al <strong>2.05%</strong> basal (<strong>Lift = 3.75x</strong>), confirmando su valor predictivo pre-clasificación.
    </p>

    <div class="subsection-title">5.2 Balanceo Sintético con SMOTE Estrictamente en Entrenamiento (Zero Leakage)</div>
    <p>
        Para contrarrestar la asimetría 1:47.7 sin incurrir en fugas de información, se aplicó la técnica <strong>SMOTE (<em>Synthetic Minority Over-sampling Technique</em>)</strong> con estrategia de muestreo α = 0.30 <strong>exclusivamente sobre los 80,000 registros de entrenamiento</strong> (X_train). La clase fraudulenta se incrementó de 1,644 a 23,506 ejemplos sintéticos mediante interpolación k-NN (k=5), manteniendo el conjunto de prueba (X_test, 20,000 filas) intacto con la distribución real no alterada.
    </p>

    <div class="subsection-title">5.3 Justificación Rigurosa de los Modelos Seleccionados</div>
    <p>
        La selección de algoritmos respondió a un diseño experimental escalonado para contrastar paradigmas analíticos complementarios:
    </p>
    <ul style="margin: 2px 0 5px 15px; padding: 0;">
        <li><strong>Baseline Mayoritario (Dummy Classifier):</strong> Imprescindible para desenmascarar la <em>Paradoja del Accuracy</em>. Al predecir siempre "Legítima", obtiene un Accuracy engañoso de 97.95% con un <strong>Recall de 0.0%</strong> (0 fraudes detectados, pérdida total de capital).</li>
        <li><strong>Regresión Logística (SMOTE):</strong> Modelo paramétrico lineal de referencia. Revela la frontera lineal del problema; no obstante, sufre para modelar interacciones combinatorias complejas entre geolocalización, nocturnidad y desvío de monto (Recall limitado a 38.20%).</li>
        <li><strong>Árbol de Decisión CART (SMOTE):</strong> Inductor simbólico de alta interpretabilidad. Aunque susceptible al sobreajuste local (Recall 38.44%), sirvió como fundamento estructural para la extracción de reglas de negocio en la Etapa 7.</li>
        <li><strong>Random Forest + SMOTE (MODELO CAMPEÓN SELECCIONADO):</strong> Ensamble <em>Bagging</em> de 200 estimadores con sub-muestreo balanceado (`balanced_subsample`). <strong>Justificación de Elección:</strong> Logra el mayor <strong>Recall (52.80%)</strong> capturando <strong>217 de los 411 fraudes</strong> en el test ciego con un ROC-AUC de <strong>0.8286</strong>. En detección bancaria de fraude, un Falso Negativo cuesta hasta 20 veces más que una verificación temporal; Random Forest demostró la máxima solidez capturando la masa monetaria de fraude sin colapsar en falsas alarmas.</li>
        <li><strong>Gradient Boosting + SMOTE (MODELO RETADOR):</strong> Ensamble secuencial <em>Boosting</em> de 150 árboles. <strong>Justificación de Elección:</strong> Registró el mayor poder de discriminación global (<strong>ROC-AUC = 0.8370</strong> y <strong>PR-AUC = 0.1322</strong>) y la mayor Precisión (11.79% vs 8.92%), erigiéndose como el candidato retador ideal cuando la infraestructura exige minimizar llamadas operativas de revisión.</li>
    </ul>

    <table class="kdd-table">
        <thead>
            <tr>
                <th>Fase / Modelo</th>
                <th>Hiperparámetro Clave</th>
                <th>Valor Configurado</th>
                <th>Justificación Técnica en Minería de Fraude</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Isolation Forest</strong></td>
                <td>`n_estimators` / `contamination`</td>
                <td>150 / 0.035 (3.5%)</td>
                <td>Filtra anomalías no supervisadas multidimensionales sin requerir etiquetas previas</td>
            </tr>
            <tr>
                <td><strong>Balanceo SMOTE</strong></td>
                <td>`sampling_strategy` / `k_neighbors`</td>
                <td>0.30 / 5 vecinos</td>
                <td>Densifica la vecindad minoritaria evitando sobreajuste por duplicación de instancias</td>
            </tr>
            <tr>
                <td><strong>Regresión Logística</strong></td>
                <td>`C` (Regularización L2) / `max_iter`</td>
                <td>1.0 / 500</td>
                <td>Establece el plano de referencia lineal con convergencia estable</td>
            </tr>
            <tr class="champion">
                <td><strong>Random Forest (Campeón)</strong></td>
                <td>`n_est`=200, `depth`=12, `leaf`=15</td>
                <td>`class_weight='balanced_subsample'`</td>
                <td><strong>Máxima cobertura de fraude (Recall 52.8%) y resiliencia ante ruido multivariado</strong></td>
            </tr>
            <tr class="highlight">
                <td><strong>Gradient Boosting (Retador)</strong></td>
                <td>`n_est`=150, `depth`=4, `lr`=0.08</td>
                <td>`learning_rate` controlado</td>
                <td><strong>Máxima precisión y discriminación en probabilidad posterior (ROC-AUC = 0.837)</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="vsg-container compact">
        {fig3_vsg}
    </div>
    <div class="figure-caption">Figura 3. Importancia de variables por reducción de impureza Gini en Random Forest y Top 12 variables por estadístico Chi-Cuadrado χ² (generada en formato .vsg).</div>

    <div class="page-footer">
        <span>Detección Automatizada de Fraude · Proyecto Integrador Final (UdeG — CUGDL)</span>
        <span>Roberto Alejandro Chagra Martínez (208447128) · Página 3 de 5</span>
    </div>
</div>

<!-- ===========================================================================
     PÁGINA 5: ETAPA 6 KDD (EVALUACIÓN CUANTITATIVA, CURVAS Y MATRICES)
     =========================================================================== -->
<div class="page">
    <div class="page-header">
        <div class="header-title">DETECCIÓN AUTOMATIZADA DE FRAUDE · <span>Reporte Proyecto Integrador</span></div>
        <div class="header-sub">Licenciatura en Inteligencia Artificial y Ciencia de Datos · CUGDL</div>
    </div>

    <div class="section-title"><span class="bullet"></span>6. Evaluación Cuantitativa y Optimización Sensible al Costo (Etapa 6 KDD)</div>
    <div class="subsection-title">6.1 Análisis Comparativo de Métricas en Escenario Desbalanceado (n = 20,000 en Test)</div>
    <p>
        La evaluación sobre el conjunto ciego de 20,000 transacciones (19,589 legítimas y 411 fraudes reales) se rigió por métricas independientes de la distribución muestral: <strong>ROC-AUC</strong>, <strong>Precision-Recall AUC (PR-AUC)</strong>, <strong>Sensibilidad / Recall</strong> y matrices de confusión exhaustivas (Tabla 5).
    </p>

    <table class="kdd-table">
        <thead>
            <tr>
                <th>Modelo Evaluado</th>
                <th>Umbral</th>
                <th>Accuracy</th>
                <th>Precision</th>
                <th>Recall</th>
                <th>F1-Score</th>
                <th>ROC-AUC</th>
                <th>PR-AUC</th>
                <th>TP (Capturados)</th>
                <th>FN (Omitidos)</th>
                <th>FP (Falsas Alm.)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>1. Baseline Mayoritario (Dummy)</td>
                <td>0.50</td>
                <td>0.9795</td>
                <td>0.0000</td>
                <td>0.0000</td>
                <td>0.0000</td>
                <td>0.5000</td>
                <td>0.0205</td>
                <td>0</td>
                <td>411</td>
                <td>0</td>
            </tr>
            <tr>
                <td>2. Regresión Logística (SMOTE)</td>
                <td>0.40</td>
                <td>0.9159</td>
                <td>0.0990</td>
                <td>0.3820</td>
                <td>0.1572</td>
                <td>0.8144</td>
                <td>0.0915</td>
                <td>157</td>
                <td>254</td>
                <td>1,429</td>
            </tr>
            <tr>
                <td>3. Árbol de Decisión (SMOTE)</td>
                <td>0.30</td>
                <td>0.9354</td>
                <td>0.1319</td>
                <td>0.3844</td>
                <td>0.1964</td>
                <td>0.8097</td>
                <td>0.1037</td>
                <td>158</td>
                <td>253</td>
                <td>1,040</td>
            </tr>
            <tr class="champion">
                <td><strong>4. Random Forest (SMOTE) [CAMPEÓN]</strong></td>
                <td><strong>0.50</strong></td>
                <td><strong>0.8794</strong></td>
                <td><strong>0.0892</strong></td>
                <td><strong>0.5280</strong></td>
                <td><strong>0.1525</strong></td>
                <td><strong>0.8286</strong></td>
                <td><strong>0.1014</strong></td>
                <td><strong>217</strong></td>
                <td><strong>194</strong></td>
                <td><strong>2,217</strong></td>
            </tr>
            <tr class="highlight">
                <td><strong>5. Gradient Boosting (SMOTE) [RETADOR]</strong></td>
                <td><strong>0.15</strong></td>
                <td><strong>0.9237</strong></td>
                <td><strong>0.1179</strong></td>
                <td><strong>0.4185</strong></td>
                <td><strong>0.1840</strong></td>
                <td><strong>0.8370</strong></td>
                <td><strong>0.1322</strong></td>
                <td><strong>172</strong></td>
                <td><strong>239</strong></td>
                <td><strong>1,287</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="subsection-title">6.2 Calibración de Umbral Orientada a Costos y F2-Score</div>
    <p>
        Dado que el umbral ingenuo (P ≥ 0.50) castiga severamente el Recall en distribuciones asimétricas, se realizó un barrido paramétrico θ ∈ [0.15, 0.65] maximizando el <strong>F2-Score</strong>:
        <span style="display:block; text-align:center; font-weight:bold; margin: 3px 0; color:#1e1b4b;">F₂ = (5 · Precision · Recall) / (4 · Precision + Recall)</span>
        Esta ponderación asigna cuatro veces más importancia al Recall que a la Precision. En Gradient Boosting, desplazar el umbral a θ = 0.15 permitió elevar el Recall de 18% a <strong>41.85%</strong>. En Random Forest, el hiperparámetro `class_weight='balanced_subsample'` garantizó un punto de operación natural en θ = 0.50 con un Recall líder de <strong>52.80%</strong>, mitigando más de <strong>$148,000 USD</strong> en pérdidas directas proyectadas en test.
    </p>

    <div class="vsg-container small">
        {fig4_vsg}
    </div>
    <div class="figure-caption">Figura 4. Curvas ROC y Precision-Recall comparativas de los 5 algoritmos en el conjunto de prueba (generada en formato vectorial .vsg).</div>

    <div class="vsg-container small">
        {fig5_vsg}
    </div>
    <div class="figure-caption">Figura 5. Matrices de confusión de los 4 clasificadores de Machine Learning sobre el conjunto ciego de 20,000 transacciones (generada en .vsg).</div>

    <div class="page-footer">
        <span>Detección Automatizada de Fraude · Proyecto Integrador Final (UdeG — CUGDL)</span>
        <span>Roberto Alejandro Chagra Martínez (208447128) · Página 4 de 5</span>
    </div>
</div>

<!-- ===========================================================================
     PÁGINA 6: ETAPAS 7 Y 8 KDD (REGLAS DE DECISIÓN, MLOPS, CONCLUSIONES Y REPRO)
     =========================================================================== -->
<div class="page">
    <div class="page-header">
        <div class="header-title">DETECCIÓN AUTOMATIZADA DE FRAUDE · <span>Reporte Proyecto Integrador</span></div>
        <div class="header-sub">Licenciatura en Inteligencia Artificial y Ciencia de Datos · CUGDL</div>
    </div>

    <div class="section-title"><span class="bullet"></span>7. Interpretación del Conocimiento y Descubrimiento de Reglas de Decisión (Etapa 7 KDD)</div>
    <p>
        Para garantizar transparencia ante reguladores financieros y dotar a la mesa de control de directrices explicables (<em>White-Box</em>), se indujo un árbol de decisión restringido (profundidad 3, soporte mínimo 150) sobre variables sin transformar. A partir de las rutas de máxima concentración, se formalizaron y validaron empíricamente <strong>5 Reglas de Decisión Accionables</strong> sobre los 100,000 registros históricos (Tabla 6).
    </p>

    <table class="kdd-table">
        <thead>
            <tr>
                <th>Código</th>
                <th>Regla de Decisión Descubierta (Condición Booleana en Producción)</th>
                <th>Activadas</th>
                <th>Fraudes</th>
                <th>Precisión</th>
                <th>Lift vs Azar</th>
            </tr>
        </thead>
        <tbody>
            <tr class="champion">
                <td><strong>R1</strong></td>
                <td>`high_risk_country == 1` &amp; `card_present == 0` &amp; `transactions_last_1h >= 3`</td>
                <td>269</td>
                <td>91</td>
                <td><strong>33.83%</strong></td>
                <td><strong>16.46x</strong></td>
            </tr>
            <tr class="highlight">
                <td><strong>R2</strong></td>
                <td>`high_risk_country == 1` &amp; `account_age_days <= 90` (Cuenta Nueva en Alto Riesgo)</td>
                <td>565</td>
                <td>131</td>
                <td><strong>23.19%</strong></td>
                <td><strong>11.28x</strong></td>
            </tr>
            <tr>
                <td><strong>R3</strong></td>
                <td>`transaction_hour <= 4` &amp; `international == 1` &amp; `card_present == 0` (Madrugada)</td>
                <td>902</td>
                <td>114</td>
                <td><strong>12.64%</strong></td>
                <td><strong>6.15x</strong></td>
            </tr>
            <tr>
                <td><strong>R4</strong></td>
                <td>`amount_vs_avg_ratio > 4.8` &amp; `num_chargebacks_ever >= 2` &amp; `card_present == 0`</td>
                <td>611</td>
                <td>62</td>
                <td><strong>10.15%</strong></td>
                <td><strong>4.94x</strong></td>
            </tr>
            <tr class="highlight">
                <td><strong>R5</strong></td>
                <td>`composite_risk_index >= 5` (Acumulación Multiseñal de Factores Débiles)</td>
                <td>2,859</td>
                <td>575</td>
                <td><strong>20.11%</strong></td>
                <td><strong>9.79x</strong></td>
            </tr>
        </tbody>
    </table>

    <div class="vsg-container compact">
        {fig6_vsg}
    </div>
    <div class="figure-caption">Figura 6. Árbol de decisión interpretable en unidades físicas y validación empírica del Lift de riesgo de las 5 reglas descubiertas (generada en formato .vsg).</div>

    <div class="section-title"><span class="bullet"></span>8. Puesta en Producción, MLOps e Inferencia en Tiempo Real (Etapa 8 KDD)</div>
    <p>
        Los artefactos generados fueron serializados en <span class="code-tag">models/</span> (`scaler.joblib`, `isolation_forest.joblib`, `fraud_classifier.joblib` y `model_columns.json`). La clase de inferencia <span class="code-tag">FraudInferenceEngine</span> ejecuta en menos de <strong>12 milisegundos</strong> la imputación semántica, el cálculo de las 8 variables derivadas, el escalamiento robusto, el score de aislamiento y la evaluación tripartita del veredicto: <span class="badge-pill pink">DECLINE</span> si se viola una regla crítica (R1/R5) o P ≥ 0.70; <span class="badge-pill blue">MANUAL_REVIEW</span> si P ≥ 0.35 o hay anomalía/regla moderada; o <span class="badge-pill green">APPROVE</span>. Se integró una aplicación interactiva en Streamlit (`app.py`), despacho de alertas multi-canal (SMS y Webhook JSON) y orquestación periódica mediante un DAG en Apache Airflow.
    </p>

    <div class="section-title"><span class="bullet"></span>9. Conclusiones y Trabajo Futuro</div>
    <p>
        <strong>Conclusiones:</strong> El proyecto evidenció que la detección de fraude es primordialmente un problema de ingeniería de representación y calibración orientada al costo, no de optimización ciega de <em>Accuracy</em>. La combinación híbrida de Isolation Forest (anomalías no supervisadas), Random Forest balanceado con SMOTE y un motor de reglas <em>White-Box</em> conforma una arquitectura robusta, auditable y escalable para producción transaccional de misión crítica. Como <strong>trabajo futuro</strong>, se propone la integración de redes neuronales de grafos (GNN) para rastrear colusiones entre tarjetahabientes y comercios, así como aprendizaje federado para preservar la privacidad bancaria.
    </p>

    <div class="repro-box">
        <strong>Nota de Reproducibilidad Técnica:</strong> Todas las cifras, tablas, modelos y gráficos vectoriales (<span class="code-tag">.vsg / .svg</span>) provienen de la ejecución verificada y determinista (<span class="code-tag">SEED = 42</span>) del cuaderno ejecutable <span class="code-tag">Deteccion_Automatizada_Fraude_KDD_Completo.ipynb</span> y los módulos del repositorio. Los artefactos matemáticos se conservan íntegramente en <span class="code-tag">models/</span> y <span class="code-tag">results/</span>.
    </div>

    <div class="page-footer">
        <span>Detección Automatizada de Fraude · Proyecto Integrador Final (UdeG — CUGDL)</span>
        <span>Roberto Alejandro Chagra Martínez (208447128) · Página 5 de 5</span>
    </div>
</div>

</body>
</html>
"""
    HTML_OUTPUT.write_text(html, encoding="utf-8")
    print(f"HTML generado en: {HTML_OUTPUT}")

def compile_pdf():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        raise FileNotFoundError(f"Chrome no encontrado en: {chrome_path}")

    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={PDF_OUTPUT}",
        str(HTML_OUTPUT)
    ]
    print(f"Compilando PDF con Google Chrome Headless...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if PDF_OUTPUT.exists() and PDF_OUTPUT.stat().st_size > 5000:
        print(f"✅ PDF generado exitosamente: {PDF_OUTPUT} ({PDF_OUTPUT.stat().st_size:,} bytes)")
    else:
        print(f"❌ Error al compilar PDF. Código: {res.returncode}")
        print("Stdout:", res.stdout)
        print("Stderr:", res.stderr)

    # Limpiar HTML temporal
    if HTML_OUTPUT.exists():
        HTML_OUTPUT.unlink()

if __name__ == "__main__":
    build_html_report()
    compile_pdf()
