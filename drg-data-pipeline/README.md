
# DRG Data Engineering Pipeline (Pro Version)

## 🚀 Overview
Production-style data engineering pipeline for transforming hospital data into structured JSON compliant with DRG reporting standards.

## 🧱 Architecture
- Extract: Excel ingestion
- Transform: Data cleaning and normalization
- Load: JSON output
- Validation: JSON schema validation
- API: FastAPI endpoint to serve processed data

## 🛠 Tech Stack
- Python
- Pandas
- FastAPI
- Docker
- JSON Schema

## ▶️ Run locally
```bash
pip install -r requirements.txt
python src/pipeline.py
```

## 🐳 Run with Docker
```bash
docker build -t drg-pipeline .
docker run drg-pipeline
```

## 🌐 Run API
```bash
uvicorn api.main:app --reload
```
