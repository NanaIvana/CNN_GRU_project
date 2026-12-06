# DeepVision Studio — Streamlit application

A two-module Streamlit application for the M2 Data Science Deep Learning project:
1. Skin image classification (five classes, ResNet18).
2. McDonald's (MCD) stock forecasting (20 trading sessions, optimized Return-Based GRU).

## Current status: demonstration-ready

The app starts without the large trained model files. If model artifacts are absent, it displays clearly labelled **DEMO MODE** outputs. Demo scores and forecasts are simulated; they are not produced by the trained networks.

## 1. Project structure

```text
streamlit_deep_learning_app/
├── Home.py
├── app_utils.py
├── pages/
│   ├── 1_Skin_Disease.py
│   └── 2_MCD_Forecasting.py
├── assets/
│   └── project_background.png
├── outputs/
│   └── models/
├── data/
│   └── raw/stock/
├── .streamlit/config.toml
└── requirements.txt
```

## 2. Install and run

Extract this ZIP inside your existing `SN_deep_learning` project folder. The extracted folder is `streamlit_deep_learning_app/`. The app automatically reuses the parent project's `outputs/` and `data/` folders when they exist.

Open a terminal in `SN_deep_learning/streamlit_deep_learning_app`:

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Install packages:
```bash
python -m pip install -r requirements.txt
```

Run:
```bash
streamlit run Home.py
```

Streamlit opens the app in your browser (usually http://localhost:8501).

## 3. Add the real CNN model

Copy your notebook's final inference checkpoint to your existing project folder:

`SN_deep_learning/outputs/models/resnet18_skin_disease_best.pth`

Expected architecture: torchvision ResNet18 with `model.fc = nn.Linear(model.fc.in_features, 5)`.

Important:
- Verify the class-to-index mapping from the training notebook.
- Verify the exact resize/padding method and normalization from the notebook.
- The current app assumes RGB, 224x224 aspect-preserving padding, then ImageNet normalization.
- If your checkpoint is a training checkpoint, it can be a dictionary containing `model_state_dict`; a raw state_dict is also supported.
- If the checkpoint uses a different model architecture or classifier key, adjust `load_skin_model()` in `app_utils.py`.

Class order currently configured:
1. Acne and Rosacea Photos
2. Actinic Keratosis Basal Cell Carcinoma and other Malignant Lesions
3. Atopic Dermatitis Photos
4. Cellulitis Impetigo and other Bacterial Infections
5. Eczema Photos

Do not assume this order until confirmed against `class_to_idx` in the notebook.

## 4. Add the real GRU artifacts

Copy these three files to your existing project folder `SN_deep_learning/outputs/models/`:
- `mcd_optimized_return_gru.pth`
- `mcd_return_scaler.joblib`
- `mcd_gru_config.json`

The app expects the GRU configuration keys:
`input_size`, `hidden_size`, `num_layers`, `dropout`, `forecast_horizon`, `lookback_window`.

The stock data source can remain in your existing project folder:
`SN_deep_learning/data/raw/stock/mcd_stock_history.csv`

The app tries to retrieve the latest month from Yahoo Finance and merges it with the local CSV. If internet access is unavailable, it uses the local CSV. It recreates the historical split adjustments and daily-return feature used in the notebook.

## 5. Important integration checks

Before switching to real inference:
- Confirm the CNN checkpoint's architecture and state-dict keys.
- Confirm the CNN class order and exact preprocessing.
- Confirm the GRU checkpoint and config agree on architecture.
- Confirm the stock price definition and split adjustments match the notebook.
- Run one test image and compare its output with the notebook inference demonstration.
- Compare the app's 20-session forecast with `forecast_mcd_prices()` from the notebook.

## 6. Responsible-use notes

- The skin module is an educational image-classification demonstration, not a medical diagnostic tool.
- Stock forecasts are estimates, not guaranteed prices or investment recommendations.
- Demo Mode outputs are simulated and must not be reported as trained-model performance.
