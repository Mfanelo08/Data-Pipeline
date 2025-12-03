# Quick Start Guide

## What Happens When You Run the Code

### Scenario 1: Running with Docker Compose (Recommended)

```bash
cd Data-Pipeline
docker-compose up -d
```

**What happens:**
1. ✅ **Postgres** starts and initializes database schema automatically
2. ✅ **Backend** builds Docker image, installs dependencies, starts FastAPI on port 8000
3. ✅ **Frontend** builds Docker image, installs npm packages, starts React on port 3000

**Expected result:** All services running successfully

**Then ingest sample data:**
```bash
# From Data-Pipeline directory
cd backend
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
python lambda_simulation/ingest_from_csv.py ../sample_data/heartbeat_events.csv heartbeat
python lambda_simulation/ingest_from_csv.py ../sample_data/uj_health_events.csv uj
```

**Access:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

### Scenario 2: Running Locally (Without Docker)

#### Prerequisites
- Python 3.11+ installed
- Node.js 18+ installed
- Postgres running (or use Docker for just Postgres)

#### Step 1: Start Postgres (Docker)
```bash
docker-compose up -d postgres
```

#### Step 2: Setup Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db
uvicorn app.main:app --reload
```

**Expected:** Backend running on http://localhost:8000

#### Step 3: Setup Frontend
```bash
cd frontend
npm install
npm start
```

**Expected:** Frontend running on http://localhost:3000

#### Step 4: Ingest Data
```bash
cd backend
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
```

---

## Common Issues & Solutions

### Issue 1: Import Errors When Running Ingestion Script

**Error:** `ModuleNotFoundError: No module named 'app'`

**Solution:** The script now handles this automatically by changing the working directory. If you still see errors, make sure you're running from the `backend` directory:

```bash
cd backend
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv
```

### Issue 2: Database Connection Errors

**Error:** `could not connect to server`

**Solution:** 
1. Check Postgres is running: `docker-compose ps`
2. Verify connection string matches docker-compose.yml
3. Wait a few seconds after starting Postgres for it to initialize

### Issue 3: Frontend Can't Connect to Backend

**Error:** `Network Error` or CORS errors

**Solution:**
1. Verify backend is running on port 8000
2. Check `REACT_APP_API_URL` environment variable
3. In Docker, frontend should use `http://backend:8000` (internal) or `http://localhost:8000` (external)

### Issue 4: Port Already in Use

**Error:** `Address already in use`

**Solution:**
- Stop other services using ports 3000, 8000, or 5432
- Or change ports in docker-compose.yml

---

## Verification Steps

1. **Check Postgres:**
   ```bash
   docker exec -it sigfox-postgres psql -U sigfox_user -d sigfox_db -c "SELECT COUNT(*) FROM devices;"
   ```

2. **Check Backend:**
   ```bash
   curl http://localhost:8000/api/health
   # Should return: {"status":"healthy","service":"sigfox-pipeline-api"}
   ```

3. **Check Frontend:**
   - Open http://localhost:3000
   - Should see the dashboard (may be empty if no data ingested)

4. **Check Data Ingestion:**
   ```bash
   curl http://localhost:8000/api/devices
   # Should return list of devices (empty array if no data)
   ```

---

## Next Steps

1. Ingest sample data (see commands above)
2. Explore the dashboard at http://localhost:3000
3. Check API documentation at http://localhost:8000/docs
4. Try different filters and queries

