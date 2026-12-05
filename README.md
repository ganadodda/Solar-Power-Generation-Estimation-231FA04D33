# Solar Power Generation Estimation – MLOps

Predict next-day campus solar energy generation in kWh from weather forecasts and installation metadata.

## Dataset versions
- V1: 300 synthetic regular-weather records.
- V2: 450 records (V1 plus 150 monsoon records with higher cloud cover/rainfall).
- Split: 80% training / 20% held-out within each condition before model fitting. The same held-out rows evaluate both models.
- `data/processed/features_*.csv` stores engineered features separately.

## Features
Inputs: installed capacity, panel efficiency, panel tilt, temperature, humidity, cloud cover, rainfall, global horizontal irradiance (GHI), sunshine hours.
Engineered: effective irradiance, temperature-adjusted irradiance, rain-cloud index.
Target: `energy_kwh`.

## Run (use existing environment; do not install packages if already available)
```bash
python generate_data.py
python -m src.data_pipeline
python prefect_flow.py
```
The Prefect flow runs preprocessing, validation-based parameter selection, training, held-out evaluation and MLflow registration. MLflow uses a local SQLite tracking database (`mlflow.db`).

## API
```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
In another terminal:
```bash
curl http://127.0.0.1:8000/health
python api_demo.py
```
`/predict` validates inputs and returns `estimated_energy_kwh` in kWh. No Swagger UI is needed.

## Tests / CI
```bash
python -m pytest -q
```
GitHub Actions runs data generation, preprocessing and tests on push / pull request.

## Reproducibility and caveats
All records are synthetic and generated with a deterministic seed. They demonstrate the MLOps lifecycle, not a calibrated forecast for a real campus. For deployment, replace synthetic weather inputs with the campus' next-day weather forecast and calibrate the generation equation using inverter/meter readings.
