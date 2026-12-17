# 🧠 Machine Learning Pipeline with DVC, MLflow & DagsHub

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?logo=python" />
  <img src="https://img.shields.io/badge/DVC-Enabled-purple?logo=dvc" />
  <img src="https://img.shields.io/badge/MLflow-Tracking-orange?logo=mlflow" />
  <img src="https://img.shields.io/badge/DagsHub-Connected-yellow" />
  <img src="https://img.shields.io/badge/Scikit--Learn-RandomForest-green?logo=scikit-learn" />
</p>

<p align="center">
  <img height="140" src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/python.svg" />
  <img height="140" src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/dvc.svg" />
  <img height="140" src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/mlflow.svg" />
  <img height="140" src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/github.svg" />
</p>

<p align="center">
  <a href="https://dagshub.com/md-zaid-10/ML_Pipeline">☁️ DagsHub Repository</a> •
  <a href="https://dagshub.com/md-zaid-10/ML_Pipeline.mlflow">📘 MLflow Experiments</a> •
  <a href="https://github.com/md-zaid-10/ML-Pipeline-with-DVC-MLFlow-DagsHub">🐙 GitHub Repository</a>
</p>

---

<!-- ============================================== -->
<!--                PROJECT SUMMARY                 -->
<!-- ============================================== -->

<h2 align="center">📝 Project Summary</h2>

<p align="center">
This project delivers a complete <b>MLOps-driven Machine Learning Pipeline</b> using
<b>📦 DVC</b>, <b>📘 MLflow</b>, <b>☁️ DagsHub</b>, and <b>🐍 Python</b>.
It trains a <b>🌲 Random Forest Classifier</b> on the
<b>🩺 Pima Indians Diabetes Dataset</b> with reproducible, version-controlled stages.
</p>

---

<!-- ============================================== -->
<!--                    DATASET                     -->
<!-- ============================================== -->

<h2 align="center">🩺 Dataset</h2>

📄 **File:** `data/raw/data.csv` (tracked by DVC via `data/raw/data.csv.dvc`)  
🔢 **Samples:** 768  
🎯 **Target:** `Outcome` (1 = diabetic, 0 = non-diabetic)

| Feature | Description |
|---------|-------------|
| 🤰 `Pregnancies` | Number of pregnancies |
| 🍬 `Glucose` | Plasma glucose concentration |
| 💓 `BloodPressure` | Diastolic blood pressure (mm Hg) |
| 📏 `SkinThickness` | Triceps skin fold thickness (mm) |
| 💉 `Insulin` | 2-hour serum insulin (mu U/ml) |
| ⚖️ `BMI` | Body mass index |
| 🧬 `DiabetesPedigreeFunction` | Diabetes pedigree function |
| 🎂 `Age` | Age in years |

---

<!-- ============================================== -->
<!--                PIPELINE STAGES                 -->
<!-- ============================================== -->

<h2 align="center">🔄 Pipeline Flow</h2>

```text
 data/raw/data.csv
        │
        ▼
 ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
 │ 🧹 preprocess │ ──▶ │   🤖 train    │ ──▶ │ 📊 evaluate   │
 └──────────────┘      └──────────────┘      └──────────────┘
        │                     │                     │
        ▼                     ▼                     ▼
 data/processed/       models/model.pkl       accuracy logged
   data.csv            + MLflow run           to MLflow
```

---

<h2 align="center">🔹 🧹 Preprocessing Stage 🔹</h2>

📄 **Script:** `src/preprocess.py`  
📦 **Versioned Using:** DVC  
💾 **Output:** `data/processed/data.csv`

### ✨ What This Stage Does:
- Reads input/output paths from `params.yaml`
- Loads raw CSV from `data/raw/`
- Writes the processed dataset to `data/processed/`
- Produces fully reproducible processed data

---

<h2 align="center">🔹 🤖 Training Stage 🔹</h2>

📄 **Script:** `src/train.py`  
📘 **Tracked using:** MLflow (on DagsHub)  
📦 **Model Versioning:** DVC  
🧠 **Algorithm:** Random Forest Classifier  
💾 **Output:** `models/model.pkl`

### ✨ What This Stage Does:
- Splits data into train/test sets (80/20)
- Performs Grid Search hyperparameter tuning (3-fold CV) over:

  | Hyperparameter | Values |
  |----------------|--------|
  | `n_estimators` | 100, 200 |
  | `max_depth` | 5, 10, None |
  | `min_samples_split` | 2, 5 |
  | `min_samples_leaf` | 1, 2 |

- Logs everything to MLflow:
  - 📈 Accuracy  
  - ⚙️ Best Hyperparameters  
  - 📊 Confusion Matrix  
  - 🧾 Classification Report  
  - 📦 Trained Model Artifact (registered as **"Best Model"**)  
- Saves the best model locally as `models/model.pkl`

---

<h2 align="center">🔹 📊 Evaluation Stage 🔹</h2>

📄 **Script:** `src/evaluate.py`  
📘 **Tracked using:** MLflow  

### ✨ What This Stage Does:
- Loads trained model from `models/model.pkl`  
- Computes predictions on the dataset  
- Logs the accuracy metric to MLflow  
- Makes results comparable across model versions  

> 🟣 **Colorized Callout:**  
> Keeps the evaluation transparent, repeatable, and fully trackable across model versions.

---

<!-- ============================================== -->
<!--                  WHY THIS PIPELINE             -->
<!-- ============================================== -->

<h2 align="center">🎯 Why This Pipeline?</h2>

### ✔ 🔁 **Reproducibility**  
DVC guarantees identical results across environments by version-controlling:
- Data  
- Models  
- Parameters  
- Pipeline stages  

### ✔ 📈 **Experimentation**  
MLflow tracks:
- Metrics  
- Hyperparameters  
- Artifacts  
- Models  

➡️ Makes it easy to compare hundreds of experiments.

### ✔ 🤝 **Collaboration**  
DVC + MLflow + Git + DagsHub create a full cloud-ready MLOps stack.

### ✔ 🎓 **Research & Team Use**
Ideal for:
- Research workflows  
- Academic ML projects  
- DS team collaboration  
- MLOps learning & demos  

---

<!-- ============================================== -->
<!--                  TECH STACK                    -->
<!-- ============================================== -->

<h2 align="center">🛠 Tech Stack</h2>

| Icon | Technology | Purpose |
|------|------------|---------|
| 🐍 | Python 3.10 | Main programming language |
| 🐼 | Pandas | Data loading & manipulation |
| 🔢 | Scikit-learn | Model training, tuning & evaluation |
| 📦 | DVC | Data, model & pipeline versioning |
| 📘 | MLflow | Experiment tracking & model registry |
| ☁️ | DagsHub | Remote DVC storage + hosted MLflow UI |
| 🐙 | Git & GitHub | Code versioning |

---

<!-- ============================================== -->
<!--                PROJECT STRUCTURE               -->
<!-- ============================================== -->

<h2 align="center">📁 Project Structure</h2>

```text
ML_Pipeline/
├── data/
│   ├── raw/
│   │   ├── data.csv          # 🩺 Raw Pima Indians Diabetes dataset
│   │   └── data.csv.dvc      # 📦 DVC pointer file
│   └── processed/
│       └── data.csv          # 🧹 Output of the preprocess stage
├── models/
│   └── model.pkl             # 🤖 Trained Random Forest model
├── src/
│   ├── __init__.py
│   ├── preprocess.py         # 🧹 Preprocessing stage
│   ├── train.py              # 🤖 Training + hyperparameter tuning
│   └── evaluate.py           # 📊 Evaluation stage
├── dvc.yaml                  # 🧩 DVC pipeline definition
├── dvc.lock                  # 🔒 Locked pipeline state
├── params.yaml               # ⚙️ Pipeline parameters
├── requirements.txt          # 📋 Python dependencies
└── README.md
```

---

<!-- ============================================== -->
<!--                   PARAMETERS                   -->
<!-- ============================================== -->

<h2 align="center">⚙️ Parameters (<code>params.yaml</code>)</h2>

```yaml
preprocess:
  input: data/raw/data.csv
  output: data/processed/data.csv

train:
  data: data/raw/data.csv
  model: models/model.pkl
  random_state: 42
  n_estimators: 100
  max_depth: 5
```

> 💡 Changing any tracked parameter makes DVC re-run only the affected stages on the next `dvc repro`.

---

<!-- ============================================== -->
<!--                 GETTING STARTED                -->
<!-- ============================================== -->

<h2 align="center">🚀 Getting Started</h2>

### 1️⃣ Clone the repository
```bash
git clone https://github.com/md-zaid-10/ML-Pipeline-with-DVC-MLFlow-DagsHub.git
cd ML-Pipeline-with-DVC-MLFlow-DagsHub
```

### 2️⃣ Create a virtual environment & install dependencies
```bash
python3.10 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install pandas pyyaml
```

### 3️⃣ Pull data & models from the DagsHub remote
```bash
dvc pull
```

### 4️⃣ Configure MLflow tracking
The tracking URI and DagsHub credentials are set at the top of `src/train.py` and `src/evaluate.py`.
To log to your own DagsHub repository, update `MLFLOW_TRACKING_URI`, `MLFLOW_TRACKING_USERNAME`
and `MLFLOW_TRACKING_PASSWORD` with your own values (your DagsHub token).

### 5️⃣ Run the full pipeline
```bash
dvc repro
```

### 6️⃣ View experiments
Open the MLflow UI on DagsHub:  
👉 https://dagshub.com/md-zaid-10/ML_Pipeline.mlflow

---

<!-- ============================================== -->
<!--            DVC PIPELINE STAGE CREATION         -->
<!-- ============================================== -->

<h2 align="center">🧩 DVC Pipeline Stage Creation (Reference)</h2>

```bash
# 🧹 Preprocessing Stage
dvc stage add -n preprocess \
    -p preprocess.input,preprocess.output \
    -d src/preprocess.py -d data/raw/data.csv \
    -o data/processed/data.csv \
    python src/preprocess.py

# 🤖 Training Stage
dvc stage add -n train \
    -p train.data,train.model,train.random_state,train.n_estimators,train.max_depth \
    -d src/train.py -d data/raw/data.csv \
    -o models/model.pkl \
    python src/train.py

# 📊 Evaluation Stage
dvc stage add -n evaluate \
    -d src/evaluate.py -d models/model.pkl -d data/raw/data.csv \
    python src/evaluate.py
```

---

<!-- ============================================== -->
<!--                 USEFUL COMMANDS                -->
<!-- ============================================== -->

<h2 align="center">🧰 Useful DVC Commands</h2>

| Command | Description |
|---------|-------------|
| `dvc repro` | ▶️ Reproduce the pipeline (runs only changed stages) |
| `dvc dag` | 🕸️ Visualize the pipeline graph |
| `dvc status` | 🔍 Show which stages are out of date |
| `dvc push` | ⬆️ Upload data & models to the DagsHub remote |
| `dvc pull` | ⬇️ Download data & models from the DagsHub remote |
| `dvc params diff` | ⚖️ Compare parameters between commits |

---

<p align="center">
  Made with ❤️ using <b>DVC</b>, <b>MLflow</b> & <b>DagsHub</b>
</p>
