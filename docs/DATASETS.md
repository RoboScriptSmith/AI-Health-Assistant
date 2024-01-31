# Clinical Datasets & Input Bounds

| Condition | Dataset | Rows | Features | Target Column |
|---|---|---|---|---|
| Diabetes | `dataset/diabetes.csv` | 768 | 8 | `Outcome` |
| Heart Disease | `dataset/heart.csv` | 303 | 13 | `target` |
| Parkinson's | `dataset/parkinsons.csv` | 195 | 22 acoustic features | `status` |

All screening endpoints validate input finiteness and acceptable numeric ranges before invoking model inference.
