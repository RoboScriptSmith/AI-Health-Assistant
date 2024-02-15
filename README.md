# AI-Health-Assistant

Multi-disease predictive health screening platform supporting **Diabetes**, **Heart Disease**, and **Parkinson's Disease**, built with Streamlit, FastAPI, SQLite audit tracking, and a dual scikit-learn / pure-NumPy ML pipeline.

> **Disclaimer:** Educational ML decision-support application only; predictions are not medical diagnoses.

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Run FastAPI Service
```bash
uvicorn api:app --reload
```

### Run CLI & Tests
```bash
python cli.py datasets
python cli.py evaluate
python -m unittest discover -s tests -v
```

---
Release Version: `1.0.0`
