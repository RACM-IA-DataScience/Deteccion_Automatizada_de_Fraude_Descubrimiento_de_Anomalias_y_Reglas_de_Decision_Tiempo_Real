# 🚀 Guía y Orden de Ejecución del Proyecto: Detección Automatizada de Fraude (KDD + MLOps)

> **Proyecto Final Integrador — Minería de Datos y Descubrimiento de Conocimiento (*Data Mining & KDD*)**  
> **Institución:** Centro Universitario de Guadalajara (CUGDL) — Universidad de Guadalajara  
> **Programa Académico:** Licenciatura en Inteligencia Artificial y Ciencia de Datos  
> **Autor:** Roberto Alejandro Chagra Martínez  
> **Versión del Manual:** 2.0 (Producción)

Este documento detalla de manera clara, secuencial y sin ambigüedades el **orden exacto de ejecución** para poner en marcha los distintos componentes de la plataforma de detección de fraude en tiempo real.

---

## 🎯 1. Mapa de Decisión: ¿En qué orden ejecutar según tu objetivo?

El proyecto es totalmente **modular**. No estás obligado a levantar todos los contenedores o bases de datos si solo deseas probar un componente. Identifica tu objetivo en la siguiente tabla y sigue esa ruta:

```mermaid
flowchart TD
    Start["¿Qué deseas hacer hoy?"] --> OptA["Solo quiero ver y probar la interfaz web<br>con modelos pre-entrenados"]
    Start --> OptB["Quiero persistir transacciones y ver<br>el monitor de base de datos en vivo"]
    Start --> OptC["Quiero la plataforma empresarial completa<br>con Airflow en Docker + simulación continua"]
    Start --> OptD["Quiero reentrenar los modelos desde cero<br>(las 8 etapas de Minería de Datos KDD)"]

    OptA --> RouteA["🚀 RUTA A: Demostración Rápida (30 seg)<br>1. Activar .venv<br>2. streamlit run app.py"]
    OptB --> RouteB["🗄️ RUTA B: Demostración con Base de Datos<br>1. Iniciar PostgreSQL (5432)<br>2. python sql/seed_database.py<br>3. streamlit run app.py"]
    OptC --> RouteC["⚙️ RUTA C: MLOps Completo (Airflow + Docker)<br>1. Iniciar PostgreSQL en Host<br>2. Ingestar datos semilla<br>3. docker compose up -d<br>4. streamlit run app.py"]
    OptD --> RouteD["🔬 RUTA D: Reentrenamiento KDD<br>1. Activar .venv<br>2. python src/train_and_save.py"]
```

---

### 🚀 RUTA A: Demostración Rápida y Evaluación Interactiva (¡30 Segundos!)
> **Ideal para:** Presentar la aplicación, probar los modelos de Machine Learning, simular alertas SMS y Webhooks JSON de forma inmediata **sin levantar PostgreSQL ni Docker**.

1. **Activar el entorno virtual:**
   * En Windows: `.\.venv-win\Scripts\Activate.ps1`
   * En Linux / WSL2: `source .venv/bin/activate`
2. **Iniciar la aplicación interactiva:**
   ```bash
   streamlit run app.py
   ```
3. **Acceder en el navegador:**
   * Abre `http://localhost:8501`.
   * En la barra lateral selecciona cualquiera de los **Presets en 1 Clic** (*Fraude Crítico Internacional R1*, *Transacción Legítima*, *Desviación Anómala Isolation Forest*, *Madrugada Sin Tarjeta R3*).
   * Observa el semáforo de riesgo, la probabilidad, el desglose de reglas de negocio y los mockups de SMS y Webhook JSON.

---

### 🗄️ RUTA B: Demostración con Base de Datos SQL (Auditoría en Vivo)
> **Ideal para:** Demostrar cómo se integran las transacciones evaluadas con un repositorio relacional PostgreSQL y consultar el monitor de auditoría en vivo.

1. **Iniciar el servicio local de PostgreSQL** en tu máquina (puerto `5432`).
2. **Activar el entorno virtual** de Python (`.\.venv-win\Scripts\Activate.ps1` o `source .venv/bin/activate`).
3. **Poblar la base de datos con las 100,000 transacciones iniciales:**
   ```bash
   python sql/seed_database.py --host localhost --port 5432 --user postgres --password TU_PASSWORD --dbname fraud_detection_kdd
   ```
4. **Verificar que la conexión funcione:**
   ```bash
   python src/db/db_connector.py
   ```
5. **Iniciar la aplicación Streamlit:**
   ```bash
   streamlit run app.py
   ```
6. En la pestaña **"Persistencia en Base de Datos (Auditoría SQL)"**, haz clic en *"Registrar esta Transacción y su Prediccción en PostgreSQL"* y consulta la pestaña **"Monitor de Base de Datos en Vivo"** para ver las métricas reflejadas en tiempo real.

---

### ⚙️ RUTA C: Arquitectura Empresarial MLOps (Airflow + Docker + PostgreSQL + Streamlit)
> **Ideal para:** Demostración integral de la arquitectura de datos, simulación continua en segundo plano y reentrenamiento automático.

1. **Asegurar que PostgreSQL esté corriendo en el host** (puerto `5432`) y la base de datos `fraud_detection_kdd` esté poblada con el Paso 3 de la Ruta B.
2. **Levantar el clúster de Apache Airflow en Docker (en segundo plano `-d`):**
   ```bash
   docker compose -f airflow/docker-compose.yaml up -d
   ```
3. **Verificar que los servicios de Airflow estén saludables (`healthy`):**
   ```bash
   docker compose -f airflow/docker-compose.yaml ps
   ```
   *(Debes ver `airflow-scheduler`, `airflow-dag-processor`, `airflow-worker`, `airflow-apiserver` y `redis` en estado `healthy`, y `airflow-init` con `Exited (0)`)*.
4. **Abrir el Panel de Control Web de Airflow:**
   * **URL:** `http://localhost:8080`
   * **Usuario:** `airflow`
   * **Contraseña:** `airflow`
   * Verifica que el DAG `fraud_simulation_pipeline` esté activo (se ejecuta cada 5 minutos inyectando y calificando lotes de 10 a 50 transacciones en PostgreSQL).
5. **Iniciar Streamlit en tu consola local:**
   ```bash
   streamlit run app.py
   ```
   En la pestaña *"Monitor de Base de Datos en Vivo"*, podrás presionar *"Refrescar Métricas"* y ver cómo el contador de transacciones y predicciones se incrementa automáticamente cada 5 minutos impulsado por Airflow.

---

### 🔬 RUTA D: Reentrenamiento Científico KDD (8 Etapas desde Cero)
> **Ideal para:** Regenerar los modelos de Machine Learning (`models/`) y las 6 gráficas de evaluación en `results/`.
> 
> *Nota: Los modelos **ya vienen pre-entrenados y listos** en el repositorio. Solo ejecuta este paso si deseas recalibrar los algoritmos o experimentar con nuevos hiperparámetros.*

1. **Activar el entorno virtual** de Python.
2. **Ejecutar el pipeline de Minería de Datos:**
   ```bash
   python src/train_and_save.py
   ```
3. Este script ejecutará:
   * Diagnóstico de valores atípicos con criterio $1.5 \times \text{IQR}$ de Tukey.
   * Partición estratificada anti-fuga 80/20.
   * Balanceo de clases con `SMOTE` (30%).
   * Entrenamiento de detección no supervisada (`IsolationForest`).
   * Entrenamiento y calibración de umbral sensible al costo ($F_2$-Score) sobre clasificador supervisado (`RandomForest`).
   * Extracción e inducción de las 5 reglas de decisión *White-Box*.
   * Exportación de artefactos en `models/` y figuras en `results/`.

---

## 📋 2. Tabla Maestra de Comandos y Referencia Rápida

| Orden | Componente / Tarea | Comando (Windows / Linux) | Puerto / URL | Estado Esperado |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Activar Entorno** | `.\.venv-win\Scripts\Activate.ps1`<br>`source .venv/bin/activate` | N/A | Terminal muestra `(.venv)` |
| **2** | **Poblar PostgreSQL** | `python sql/seed_database.py --password TU_PASS` | `localhost:5432` | 100,000 transacciones migradas |
| **3** | **Validar Conexión BD** | `python src/db/db_connector.py` | `localhost:5432` | `Conexión exitosa a PostgreSQL` |
| **4** | **Iniciar Streamlit** | `streamlit run app.py` | `http://localhost:8501` | Dashboard Fintech interactivo |
| **5** | **Iniciar Airflow** | `docker compose -f airflow/docker-compose.yaml up -d` | `http://localhost:8080`<br>*(airflow / airflow)* | 5 servicios en estado `(healthy)` |
| **6** | **Verificar Airflow** | `docker compose -f airflow/docker-compose.yaml ps` | Consola | `healthy` / `Exited (0)` |
| **7** | **Detener Airflow** | `docker compose -f airflow/docker-compose.yaml down` | Consola | Contenedores detenidos |
| **8** | **CLI Simulación** | `python scripts/simulate_single_transaction.py --preset fraud` | Consola / JSON | Veredicto instantáneo de alerta |
| **9** | **Scoring Batch** | `python src/score_transactions.py` | Consola / DB | Transacciones pendientes evaluadas |
| **10**| **Reentrenamiento** | `python src/train_and_save.py` | Consola / `results/` | Modelos `.joblib` actualizados |

---

## ⚙️ 3. Paso a Paso Exhaustivo de Instalación y Dependencias

### Configuración del Entorno Virtual de Python

#### 🪟 En Windows (PowerShell):
```powershell
# 1. Crear entorno virtual optimizado para Windows
python -m venv .venv-win

# 2. Habilitar ejecución de scripts y activar entorno
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv-win\Scripts\Activate.ps1

# 3. Instalar librerías
python -m pip install --upgrade pip
pip install -r requirements-windows.txt
```

#### 🐧 En Linux / WSL2 (Ubuntu / Debian):
```bash
# 1. Crear entorno virtual
python3 -m venv .venv

# 2. Activar entorno virtual
source .venv/bin/activate

# 3. Instalar librerías
pip install --upgrade pip
pip install -r requirements-linux.txt
```

---

## 🛡️ 4. Reglas de Decisión Descubiertas (Motor White-Box)

El motor híbrido evalúa concurrentemente el score probabilístico de **Random Forest**, el aislamiento no supervisado de **Isolation Forest** y las siguientes **5 reglas de decisión determinísticas**:

| ID | Condición Lógica (`IF`) | Precisión | Factor Lift | Acción Bancaria |
| :---: | :--- | :---: | :---: | :--- |
| **R1** | `high_risk_country == 1` **AND** `card_present == 0` **AND** `transactions_last_1h >= 3` | **33.83%** | **16.46×** | **DECLINE:** Bloqueo preventivo inmediato |
| **R2** | `high_risk_country == 1` **AND** `account_age_days <= 90` | **23.19%** | **11.28×** | **DECLINE:** Autenticación forzosa 3DS / Biométrica |
| **R3** | `transaction_hour <= 4` **AND** `international == 1` **AND** `card_present == 0` | **18.70%** | **9.10×** | **MANUAL_REVIEW:** Solicitud de Token Dinámico (2FA) |
| **R4** | `amount_vs_avg_ratio > 4.8` **AND** `num_chargebacks_ever >= 2` **AND** `card_present == 0` | **24.12%** | **11.74×** | **DECLINE:** Bloqueo e investigación de contracargos |
| **R5** | `composite_risk_index >= 5` *(acumulación $\ge 5$ señales concurrentes)* | **20.11%** | **9.79×** | **DECLINE:** Bloqueo por acumulación crítica de riesgo |

---

## 🛠️ 5. Diagnóstico y Solución: ¿Por qué Docker entraba en un bucle en Linux/WSL2?

Si te preguntabas por qué antes Docker parecía quedarse atrapado en un ciclo infinito de arranque, se debió a 5 causas que **ya han sido solventadas**:

1. **Carga masiva de 50+ DAGs de ejemplo de Airflow:** Se desactivó fijando `AIRFLOW__CORE__LOAD_EXAMPLES: 'false'` en `docker-compose.yaml` y `airflow.cfg`.
2. **Reinstalación de paquetes vía pip en cada reinicio:** Se vació `_PIP_ADDITIONAL_REQUIREMENTS`, pues la imagen oficial `apache/airflow:3.3.2` ya incluye `scikit-learn`, `joblib`, `pandas` y `psycopg2`.
3. **Conflicto entre archivo `.env` y directorio `.venv`:** Se definió `env_file: .env` para evitar que Docker intentara leer directorios de entornos virtuales como archivos de texto plano.
4. **Resolución de red hacia el host:** Se agregó `extra_hosts: ["host.docker.internal:host-gateway"]` y el montaje de volumen `/opt/airflow/models`.
5. **Ejecución en primer plano vs. segundo plano:** Siempre debe usarse `docker compose -f airflow/docker-compose.yaml up -d` para no atar la terminal a los logs de los 7 contenedores.

---

## 🔧 6. Solución de Problemas Frecuentes (FAQ / Troubleshooting)

1. **Error de conexión a PostgreSQL desde contenedores de Airflow (`Connection refused` en `host.docker.internal:5432`):**
   * En Linux nativo, abre `/etc/postgresql/<version>/main/postgresql.conf` y cambia `listen_addresses = '*'`.
   * En `/etc/postgresql/<version>/main/pg_hba.conf`, agrega la subred de Docker: `host all all 172.16.0.0/12 scram-sha-256`.
   * Reinicia el servicio: `sudo systemctl restart postgresql`.
2. **El puerto 8080 o 8501 ya está en uso:**
   * En Windows puedes consultar qué proceso lo tiene ocupado: `netstat -ano | findstr :8080`.
   * Si deseas cambiar el puerto de Streamlit: `streamlit run app.py --server.port 8502`.
3. **Modelos no encontrados:**
   * Asegúrate de estar ejecutando los comandos desde la **carpeta raíz del proyecto**, donde residen las carpetas `models/` y `src/`.
