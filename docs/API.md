# FastAPI REST Reference

Start the server:

```bash
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

- `GET /health`
- `GET /api/v1/datasets`
- `POST /api/v1/predict/diabetes`
- `POST /api/v1/predict/heart`
- `POST /api/v1/predict/parkinsons`
- `GET /api/v1/history`
- `GET /api/v1/benchmarks`
