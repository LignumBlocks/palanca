# Stack y Layout

- Python 3.11, FastAPI
- Tests: pytest
- Carpeta backend: `/services/orquix-api`
- Jobs: `/opt/palanca/runs/<job_id>/`
- Frontend: `/apps/orquix-web` (Next.js)
- Integración Drive: usar Google Drive API cuando el job pasa a `completed` (subida + enlace)

## Endpoints (contratos)
- POST `/optimizer/jobs`
  - Body (ej.): `{ "type": "backfill" | "optimize", "symbol": "BTCUSDT", "timeframe": "1h", "params": {...} }`
  - Respuesta 202: `{ "job_id": "uuid", "status": "in_progress" }`
- GET `/optimizer/status/{job_id}`
  - Respuesta 200: `{ "status": "...", "progress": 0-100?, "links": { "drive": "...", "artifacts": [...] } }`