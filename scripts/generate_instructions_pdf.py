import os
import sys
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def generate_pdf():
    html_path = PROJECT_ROOT / "temp_instructions.html"
    pdf_path = PROJECT_ROOT / "INSTRUCCIONES_EJECUCION.pdf"
    
    # HTML template with modern executive styling for print/PDF
    html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Manual y Orden de Ejecución — Detección de Fraude KDD</title>
<style>
    @page {
        size: A4;
        margin: 18mm 15mm 20mm 15mm;
        @bottom-right {
            content: "Página " counter(page) " de " counter(pages);
            font-size: 8pt;
            color: #64748B;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
        @bottom-left {
            content: "Proyecto KDD: Detección Automatizada de Fraude | CUGDL - UdeG";
            font-size: 8pt;
            color: #64748B;
            font-family: 'Segoe UI', Arial, sans-serif;
        }
    }

    * {
        box-sizing: border-box;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }

    body {
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
        font-size: 9.5pt;
        line-height: 1.5;
        color: #1E293B;
        background-color: #FFFFFF;
        margin: 0;
        padding: 0;
    }

    /* Portada / Header Principal */
    .header-container {
        border-bottom: 2px solid #2563EB;
        padding-bottom: 12px;
        margin-bottom: 16px;
    }
    .header-badge {
        display: inline-block;
        background-color: #EFF6FF;
        color: #1D4ED8;
        font-size: 8pt;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        border: 1px solid #BFDBFE;
        margin-bottom: 6px;
    }
    h1 {
        font-size: 19pt;
        font-weight: 800;
        color: #0F172A;
        margin: 0 0 4px 0;
        letter-spacing: -0.3px;
    }
    .subtitle {
        font-size: 10.5pt;
        color: #475569;
        margin: 0 0 8px 0;
        font-weight: 500;
    }
    .meta-grid {
        display: flex;
        justify-content: space-between;
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 8px 14px;
        font-size: 8pt;
        color: #334155;
    }
    .meta-grid strong {
        color: #0F172A;
    }

    h2 {
        font-size: 13pt;
        font-weight: 700;
        color: #1E3A8A;
        margin: 18px 0 8px 0;
        padding-bottom: 4px;
        border-bottom: 1px solid #E2E8F0;
        page-break-after: avoid;
    }
    h3 {
        font-size: 10.5pt;
        font-weight: 700;
        color: #0F172A;
        margin: 12px 0 4px 0;
        page-break-after: avoid;
    }

    p {
        margin: 0 0 6px 0;
        text-align: justify;
    }

    /* Rutas / Workflows */
    .workflow-card {
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        margin-bottom: 12px;
        background-color: #FFFFFF;
        page-break-inside: avoid;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        overflow: hidden;
    }
    .workflow-header {
        padding: 7px 12px;
        font-weight: 700;
        font-size: 9.5pt;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .workflow-header.blue { background-color: #EFF6FF; color: #1E40AF; border-bottom: 1px solid #DBEAFE; }
    .workflow-header.green { background-color: #F0FDF4; color: #166534; border-bottom: 1px solid #DCFCE7; }
    .workflow-header.purple { background-color: #FAF5FF; color: #6B21A8; border-bottom: 1px solid #F3E8FF; }
    .workflow-header.amber { background-color: #FFFBEB; color: #92400E; border-bottom: 1px solid #FEF3C7; }
    
    .workflow-body {
        padding: 10px 14px;
    }
    .workflow-steps {
        margin: 0;
        padding-left: 20px;
    }
    .workflow-steps li {
        margin-bottom: 5px;
    }

    /* Tablas */
    table {
        width: 100%;
        border-collapse: collapse;
        font-size: 8.5pt;
        margin: 8px 0 12px 0;
        page-break-inside: avoid;
    }
    th {
        background-color: #1E293B;
        color: #FFFFFF;
        text-align: left;
        padding: 6px 8px;
        font-weight: 600;
        font-size: 8pt;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }
    td {
        padding: 6px 8px;
        border-bottom: 1px solid #E2E8F0;
        vertical-align: top;
    }
    tr:nth-child(even) td {
        background-color: #F8FAFC;
    }

    /* Bloques de Código */
    pre {
        background-color: #0F172A;
        color: #F1F5F9;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 8pt;
        padding: 8px 12px;
        border-radius: 6px;
        margin: 6px 0 10px 0;
        overflow-x: auto;
        white-space: pre-wrap;
        word-break: break-all;
        border-left: 3px solid #3B82F6;
        page-break-inside: avoid;
    }
    code {
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 8.5pt;
        background-color: #F1F5F9;
        color: #0F172A;
        padding: 1px 4px;
        border-radius: 4px;
        border: 1px solid #E2E8F0;
    }
    pre code {
        background: transparent;
        color: inherit;
        border: none;
        padding: 0;
    }

    /* Callouts / Alertas */
    .callout {
        border-radius: 6px;
        padding: 8px 12px;
        margin: 8px 0;
        font-size: 8.5pt;
        page-break-inside: avoid;
    }
    .callout-info {
        background-color: #EFF6FF;
        border-left: 4px solid #3B82F6;
        color: #1E3A8A;
    }
    .callout-warning {
        background-color: #FFFBEB;
        border-left: 4px solid #F59E0B;
        color: #92400E;
    }
    .callout-success {
        background-color: #F0FDF4;
        border-left: 4px solid #10B981;
        color: #065F46;
    }
    .callout-danger {
        background-color: #FEF2F2;
        border-left: 4px solid #EF4444;
        color: #991B1B;
    }

    .badge {
        display: inline-block;
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 7.5pt;
        font-weight: 700;
        text-transform: uppercase;
    }
    .badge-blue { background: #DBEAFE; color: #1E40AF; }
    .badge-green { background: #DCFCE7; color: #166534; }
    .badge-red { background: #FEE2E2; color: #991B1B; }
    .badge-amber { background: #FEF3C7; color: #92400E; }
    .badge-purple { background: #F3E8FF; color: #6B21A8; }

    .page-break {
        page-break-before: always;
    }

    .grid-2 {
        display: flex;
        gap: 12px;
    }
    .grid-2 > div {
        flex: 1;
    }
</style>
</head>
<body>

<div class="header-container">
    <span class="header-badge">Guía Operativa & Manual de Despliegue</span>
    <h1>Orden y Guía de Ejecución del Proyecto</h1>
    <div class="subtitle">Detección Automatizada de Fraude, Minería KDD y Motor de Reglas en Tiempo Real</div>
    <div class="meta-grid">
        <div><strong>Autor:</strong> Roberto Alejandro Chagra Martínez</div>
        <div><strong>Institución:</strong> CUGDL — Universidad de Guadalajara</div>
        <div><strong>Versión:</strong> 2.0 (Producción)</div>
        <div><strong>Fecha:</strong> Octubre / Noviembre 2026</div>
    </div>
</div>

<h2>🎯 1. Mapa de Decisión: ¿En qué orden ejecutar según tu objetivo?</h2>
<p>
El proyecto está diseñado de forma modular. <strong>No es necesario levantar todos los servicios</strong> si solo deseas probar un componente. Elige la ruta que mejor se adapte a tu objetivo actual:
</p>

<!-- Ruta A -->
<div class="workflow-card">
    <div class="workflow-header green">
        <span>🚀 RUTA A: Demostración Rápida y Evaluación Interactiva (¡30 Segundos!)</span>
        <span class="badge badge-green">Recomendado para evaluar</span>
    </div>
    <div class="workflow-body">
        <p><strong>Objetivo:</strong> Ver y probar de inmediato la aplicación web con modelos de Machine Learning pre-entrenados, simular alertas SMS y Webhooks JSON. <em>(No requiere Docker ni PostgreSQL)</em>.</p>
        <ol class="workflow-steps">
            <li><strong>Paso 1:</strong> Activar entorno virtual:
                <code>.\\.venv-win\\Scripts\\Activate.ps1</code> (Windows) o <code>source .venv/bin/activate</code> (Linux).
            </li>
            <li><strong>Paso 2:</strong> Iniciar la interfaz web:
                <code>streamlit run app.py</code>
            </li>
            <li><strong>Paso 3:</strong> Abrir el navegador en <code>http://localhost:8501</code> y probar los escenarios en 1 clic.</li>
        </ol>
    </div>
</div>

<!-- Ruta B -->
<div class="workflow-card">
    <div class="workflow-header blue">
        <span>🗄️ RUTA B: Demostración con Base de Datos SQL (Auditoría en Vivo)</span>
        <span class="badge badge-blue">Persistencia SQL</span>
    </div>
    <div class="workflow-body">
        <p><strong>Objetivo:</strong> Evaluar transacciones y almacenar el historial de auditoría y predicciones en PostgreSQL con 100,000 transacciones históricas.</p>
        <ol class="workflow-steps">
            <li><strong>Paso 1:</strong> Iniciar servicio de PostgreSQL en el puerto <code>5432</code>.</li>
            <li><strong>Paso 2:</strong> Activar entorno virtual de Python.</li>
            <li><strong>Paso 3:</strong> Migrar esquemas y cargar el dataset:
                <pre>python sql/seed_database.py --host localhost --port 5432 --user postgres --password TU_PASSWORD</pre>
            </li>
            <li><strong>Paso 4:</strong> Verificar la conexión: <code>python src/db/db_connector.py</code></li>
            <li><strong>Paso 5:</strong> Iniciar la aplicación web: <code>streamlit run app.py</code> y consultar la pestaña <em>"Monitor de Base de Datos en Vivo"</em>.</li>
        </ol>
    </div>
</div>

<!-- Ruta C -->
<div class="workflow-card">
    <div class="workflow-header purple">
        <span>⚙️ RUTA C: Arquitectura Empresarial MLOps (Airflow + Docker + PostgreSQL + Streamlit)</span>
        <span class="badge badge-purple">Pipeline Completo</span>
    </div>
    <div class="workflow-body">
        <p><strong>Objetivo:</strong> Desplegar el sistema automatizado completo con micro-lotes cada 5 minutos y reentrenamiento semanal programado.</p>
        <ol class="workflow-steps">
            <li><strong>Paso 1:</strong> Iniciar PostgreSQL local y ejecutar la semilla: <code>python sql/seed_database.py</code>.</li>
            <li><strong>Paso 2:</strong> Levantar clúster Airflow en Docker en 2° plano:
                <pre>docker compose -f airflow/docker-compose.yaml up -d</pre>
            </li>
            <li><strong>Paso 3:</strong> Verificar salud de contenedores: <code>docker compose -f airflow/docker-compose.yaml ps</code>.</li>
            <li><strong>Paso 4:</strong> Acceder a Airflow en <code>http://localhost:8080</code> (<code>airflow / airflow</code>) y activar los DAGs.</li>
            <li><strong>Paso 5:</strong> Abrir Streamlit (<code>streamlit run app.py</code>) para observar cómo ingresan transacciones simuladas automáticamente.</li>
        </ol>
    </div>
</div>

<!-- Ruta D -->
<div class="workflow-card">
    <div class="workflow-header amber">
        <span>🔬 RUTA D: Reentrenamiento Científico KDD (8 Etapas desde Cero)</span>
        <span class="badge badge-amber">Machine Learning</span>
    </div>
    <div class="workflow-body">
        <p><strong>Objetivo:</strong> Ejecutar el pipeline de Minería de Datos completo (Outliers IQR, SMOTE, Random Forest, Isolation Forest, Calibración de Umbral F2 y extracción de reglas R1–R5).</p>
        <ol class="workflow-steps">
            <li><strong>Paso 1:</strong> Activar entorno virtual.</li>
            <li><strong>Paso 2:</strong> Ejecutar el script central de entrenamiento:
                <pre>python src/train_and_save.py</pre>
            </li>
            <li><strong>Paso 3:</strong> Los artefactos se serializan automáticamente en <code>models/</code> y las gráficas analíticas en <code>results/</code>.</li>
        </ol>
    </div>
</div>

<div class="page-break"></div>

<h2>📋 2. Tabla Maestra de Comandos y Referencia Rápida</h2>
<table>
    <thead>
        <tr>
            <th style="width: 18%;">Componente</th>
            <th style="width: 42%;">Comando a Ejecutar</th>
            <th style="width: 20%;">URL / Puerto</th>
            <th style="width: 20%;">Requisito Previo</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>1. Entorno Python</strong></td>
            <td>
                <code>.\\.venv-win\\Scripts\\Activate.ps1</code> <em>(Win)</em><br>
                <code>source .venv/bin/activate</code> <em>(Linux)</em>
            </td>
            <td>N/A (Local)</td>
            <td>Python 3.10 – 3.12</td>
        </tr>
        <tr>
            <td><strong>2. Base de Datos</strong></td>
            <td>
                <code>python sql/seed_database.py --password TU_PASS</code>
            </td>
            <td>PostgreSQL: <code>5432</code></td>
            <td>Postgres corriendo</td>
        </tr>
        <tr>
            <td><strong>3. Test Conexión DB</strong></td>
            <td>
                <code>python src/db/db_connector.py</code>
            </td>
            <td>PostgreSQL: <code>5432</code></td>
            <td>Paso 2 completado</td>
        </tr>
        <tr>
            <td><strong>4. App Web (Streamlit)</strong></td>
            <td>
                <code>streamlit run app.py</code>
            </td>
            <td><code>http://localhost:8501</code></td>
            <td>Entorno Python activo</td>
        </tr>
        <tr>
            <td><strong>5. Iniciar Airflow</strong></td>
            <td>
                <code>docker compose -f airflow/docker-compose.yaml up -d</code>
            </td>
            <td><code>http://localhost:8080</code><br><em>(airflow / airflow)</em></td>
            <td>Docker Desktop / Engine</td>
        </tr>
        <tr>
            <td><strong>6. Estado Airflow</strong></td>
            <td>
                <code>docker compose -f airflow/docker-compose.yaml ps</code>
            </td>
            <td>Consola</td>
            <td>Paso 5 ejecutado</td>
        </tr>
        <tr>
            <td><strong>7. Detener Airflow</strong></td>
            <td>
                <code>docker compose -f airflow/docker-compose.yaml down</code>
            </td>
            <td>Consola</td>
            <td>Conservar volúmenes</td>
        </tr>
        <tr>
            <td><strong>8. CLI Simulación</strong></td>
            <td>
                <code>python scripts/simulate_single_transaction.py --preset fraud</code>
            </td>
            <td>Consola / JSON</td>
            <td>Entorno Python activo</td>
        </tr>
        <tr>
            <td><strong>9. Scoring Batch</strong></td>
            <td>
                <code>python src/score_transactions.py</code>
            </td>
            <td>Consola / DB</td>
            <td>PostgreSQL con datos</td>
        </tr>
        <tr>
            <td><strong>10. Reentrenamiento</strong></td>
            <td>
                <code>python src/train_and_save.py</code>
            </td>
            <td>Consola / results</td>
            <td>Entorno Python activo</td>
        </tr>
    </tbody>
</table>

<div class="callout callout-info">
    <strong>💡 Nota sobre los Modelos:</strong> Los artefactos de Machine Learning ya vienen <strong>completamente entrenados</strong> dentro de las carpetas <code>models/</code> y <code>airflow/models/</code>. No necesitas ejecutar <code>train_and_save.py</code> a menos que desees modificar la metodología de modelado o regenerar las figuras de evaluación.
</div>

<h2>⚙️ 3. Paso a Paso Exhaustivo de Instalación y Ejecución</h2>

<h3>Paso 1: Configurar el Entorno Virtual de Python e Instalar Dependencias</h3>
<p>Abre una terminal en la raíz del proyecto y ejecuta según tu sistema operativo:</p>

<div class="grid-2">
    <div>
        <strong>🪟 En Windows (PowerShell):</strong>
        <pre># 1. Crear entorno (si no existe)
python -m venv .venv-win

# 2. Activar entorno virtual
.\\.venv-win\\Scripts\\Activate.ps1

# 3. Instalar librerías de Windows
pip install --upgrade pip
pip install -r requirements-windows.txt</pre>
    </div>
    <div>
        <strong>🐧 En Linux / WSL2 (Bash):</strong>
        <pre># 1. Crear entorno
python3 -m venv .venv

# 2. Activar entorno virtual
source .venv/bin/activate

# 3. Instalar librerías de Linux
pip install --upgrade pip
pip install -r requirements-linux.txt</pre>
    </div>
</div>

<h3>Paso 2: Inicializar y Cargar PostgreSQL (100,000 Transacciones)</h3>
<p>
El script <code>sql/seed_database.py</code> crea la base de datos <code>fraud_detection_kdd</code>, define los esquemas (<code>raw</code>, <code>analytics</code>, <code>ml_ops</code>), las vistas del Feature Store y carga los datos masivos con método COPY optimizado:
</p>
<pre>python sql/seed_database.py --host localhost --port 5432 --user postgres --password TU_PASSWORD --dbname fraud_detection_kdd</pre>

<p>Para comprobar que la base de datos responde exitosamente:</p>
<pre>python src/db/db_connector.py</pre>

<div class="page-break"></div>

<h3>Paso 3: Iniciar el Clúster de Apache Airflow 3 en Docker (Sin Bucles)</h3>
<p>
Para ejecutar el pipeline automatizado de orquestación, asegúrate de tener Docker abierto y ejecuta:
</p>
<pre># 1. Levantar contenedores en segundo plano (-d)
docker compose -f airflow/docker-compose.yaml up -d

# 2. Verificar que los 5 servicios estén con estado (healthy)
docker compose -f airflow/docker-compose.yaml ps</pre>

<div class="callout callout-success">
    <strong>✅ ¿Qué servicios deben aparecer activos?</strong><br>
    <code>airflow-scheduler</code>, <code>airflow-dag-processor</code>, <code>airflow-worker</code>, <code>airflow-apiserver</code> y <code>redis</code> en estado <em>Up ... (healthy)</em>, junto con <code>airflow-init</code> en estado <em>Exited (0)</em>.
</div>

<p><strong>Acceso al Panel Web:</strong></p>
<ul>
    <li><strong>URL:</strong> <a href="http://localhost:8080">http://localhost:8080</a></li>
    <li><strong>Usuario / Contraseña:</strong> <code>airflow</code> / <code>airflow</code></li>
</ul>

<p><strong>DAGs activos en Airflow:</strong></p>
<ol>
    <li><code>fraud_simulation_pipeline</code>: Se ejecuta cada 5 minutos (<code>*/5 * * * *</code>), inyectando micro-lotes de 10 a 50 transacciones en <code>raw.transactions</code> y registrando las predicciones en <code>raw.predictions</code>.</li>
    <li><code>fraud_model_retraining_pipeline</code>: Se ejecuta semanalmente (<code>@weekly</code>) para evaluar deriva de concepto y reentrenar artefactos.</li>
</ol>

<p><strong>Comandos útiles de gestión de Docker:</strong></p>
<pre># Ver las últimas 40 líneas de logs sin quedar bloqueado en la terminal
docker compose -f airflow/docker-compose.yaml logs --tail 40 airflow-scheduler

# Detener todos los contenedores conservando la información
docker compose -f airflow/docker-compose.yaml down

# Reiniciar clúster limpiando volúmenes internos de Airflow
docker compose -f airflow/docker-compose.yaml down -v</pre>

<h3>Paso 4: Ejecutar el Centro de Operaciones Web Interactivo (Streamlit)</h3>
<p>Con tu entorno virtual activado en la raíz del proyecto, inicia la interfaz visual:</p>
<pre>streamlit run app.py</pre>
<p>Se abrirá automáticamente en tu navegador: <code>http://localhost:8501</code>.</p>

<div class="callout callout-info">
    <strong>Funcionalidades del Centro de Operaciones:</strong>
    <ul>
        <li><strong>Presets en 1 Clic:</strong> Transacción Legítima, Fraude Crítico Internacional (R1), Anomalía Isolation Forest, Madrugada Sin Tarjeta (R3) o Personalizado.</li>
        <li><strong>Veredicto Tripartito:</strong> <code>DECLINE</code> (bloqueo preventivo), <code>MANUAL_REVIEW</code> (solicitud 2FA/token) o <code>APPROVE</code> (autorizada).</li>
        <li><strong>Simulador Multicanal:</strong> Mockup visual del SMS bancario despachado y payload JSON del Webhook para SOC/SIEM.</li>
        <li><strong>Monitor en Vivo:</strong> Visualización de transacciones entrantes y distribución de acciones en PostgreSQL.</li>
    </ul>
</div>

<h3>Paso 5: Evaluación Rápida por Línea de Comandos (CLI)</h3>
<pre># Probar transacción fraudulenta típica
python scripts/simulate_single_transaction.py --preset fraud

# Probar transacción normal cotidiana
python scripts/simulate_single_transaction.py --preset normal

# Probar transacción con parámetros a medida y exportación JSON
python scripts/simulate_single_transaction.py --amount 3200 --high-risk-country 1 --card-present 0 --json</pre>

<div class="page-break"></div>

<h2>🛡️ 4. Reglas de Decisión Descubiertas (Motor White-Box)</h2>
<p>
El proceso KDD extrajo 5 reglas determinísticas interpretables que operan en conjunto con el modelo Random Forest y el Isolation Forest:
</p>

<table>
    <thead>
        <tr>
            <th style="width: 8%;">Regla</th>
            <th style="width: 44%;">Condición Lógica (IF)</th>
            <th style="width: 14%;">Precisión</th>
            <th style="width: 14%;">Factor Lift</th>
            <th style="width: 20%;">Acción Bancaria</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>R1</strong></td>
            <td><code>high_risk_country == 1</code> AND <code>card_present == 0</code> AND <code>tx_1h >= 3</code></td>
            <td><strong>33.83%</strong></td>
            <td><strong>16.46×</strong></td>
            <td><span class="badge badge-red">DECLINE</span> Bloqueo preventivo</td>
        </tr>
        <tr>
            <td><strong>R2</strong></td>
            <td><code>high_risk_country == 1</code> AND <code>account_age_days &lt;= 90</code></td>
            <td><strong>23.19%</strong></td>
            <td><strong>11.28×</strong></td>
            <td><span class="badge badge-red">DECLINE</span> 3DS / Biométrica</td>
        </tr>
        <tr>
            <td><strong>R3</strong></td>
            <td><code>transaction_hour &lt;= 4</code> AND <code>international == 1</code> AND <code>card_present == 0</code></td>
            <td><strong>18.70%</strong></td>
            <td><strong>9.10×</strong></td>
            <td><span class="badge badge-amber">MANUAL_REVIEW</span> Token 2FA</td>
        </tr>
        <tr>
            <td><strong>R4</strong></td>
            <td><code>amount_vs_avg_ratio &gt; 4.8</code> AND <code>chargebacks &gt;= 2</code> AND <code>card_present == 0</code></td>
            <td><strong>24.12%</strong></td>
            <td><strong>11.74×</strong></td>
            <td><span class="badge badge-red">DECLINE</span> Auditoría fraude</td>
        </tr>
        <tr>
            <td><strong>R5</strong></td>
            <td><code>composite_risk_index &gt;= 5</code> (acumulación de señales concurrentes)</td>
            <td><strong>20.11%</strong></td>
            <td><strong>9.79×</strong></td>
            <td><span class="badge badge-red">DECLINE</span> Riesgo concurrente</td>
        </tr>
    </tbody>
</table>

<h2>🔧 5. Solución de Problemas Frecuentes (FAQ / Troubleshooting)</h2>

<div class="callout callout-danger">
    <strong>1. ¿Por qué Docker entraba en un bucle infinito en Linux / WSL2 anteriormente?</strong><br>
    Estaba provocado por: 1) Carga masiva de 50+ DAGs de prueba que fallaban cada minuto, 2) Reinstalación de paquetes vía pip en cada arranque, 3) <code>docker-compose.yaml</code> apuntando a una carpeta <code>.venv</code> en vez del archivo <code>.env</code>, y 4) Ejecutar <code>docker compose up</code> en primer plano. <strong>Todo esto ya fue corregido en el repositorio</strong>: los DAGs de ejemplo están desactivados, <code>_PIP_ADDITIONAL_REQUIREMENTS</code> está limpio y los contenedores inician en 15 segundos con <code>up -d</code>.
</div>

<div class="callout callout-warning">
    <strong>2. Conexión rechazada a PostgreSQL desde Docker (<code>host.docker.internal:5432</code>):</strong><br>
    En Linux nativo, PostgreSQL solo escucha en <code>127.0.0.1</code>. Para resolverlo:
    <ol style="margin: 4px 0 0 0; padding-left: 18px;">
        <li>En <code>/etc/postgresql/&lt;version&gt;/main/postgresql.conf</code>, fijar <code>listen_addresses = '*'</code>.</li>
        <li>En <code>/etc/postgresql/&lt;version&gt;/main/pg_hba.conf</code>, agregar: <code>host all all 172.16.0.0/12 scram-sha-256</code>.</li>
        <li>Reiniciar el servicio: <code>sudo systemctl restart postgresql</code>.</li>
    </ol>
</div>

<div class="callout callout-info">
    <strong>3. Error de dependencias o colisión entre Windows y WSL2:</strong><br>
    El repositorio cuenta con dos carpetas separadas recomendadas: <code>.venv-win</code> para entornos nativos de Windows y <code>.venv</code> para Linux/WSL2. Si cambias de entorno, activa siempre el correspondiente a tu terminal.
</div>

<div style="margin-top: 24px; padding-top: 10px; border-top: 1px solid #CBD5E1; text-align: center; font-size: 8pt; color: #64748B;">
    Documento oficial del Proyecto KDD de Detección de Fraude — Centro Universitario de Guadalajara (CUGDL) — Licenciatura en Inteligencia Artificial y Ciencia de Datos
</div>

</body>
</html>
"""
    
    html_path.write_text(html_content, encoding="utf-8")
    print(f"HTML temporal generado en: {html_path}")
    
    # Run Chrome headless to generate PDF
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={pdf_path}",
        str(html_path)
    ]
    
    print("Ejecutando Google Chrome Headless para compilar el PDF...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    
    if pdf_path.exists() and pdf_path.stat().st_size > 1000:
        print(f"✅ PDF generado exitosamente en: {pdf_path} (Tamaño: {pdf_path.stat().st_size:,} bytes)")
    else:
        print(f"❌ Error al generar PDF. Código: {res.returncode}")
        print("Salida:", res.stdout)
        print("Error:", res.stderr)
        
    if html_path.exists():
        html_path.unlink()

if __name__ == "__main__":
    generate_pdf()
