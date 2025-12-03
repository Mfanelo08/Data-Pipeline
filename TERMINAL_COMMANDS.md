# Exact Terminal Commands to Run the Project

Copy and paste these commands exactly as shown.

## Step 1: Navigate to Project Directory

```bash
cd "C:\Users\user\My Repo\Data-Pipeline"
```

(Or wherever your Data-Pipeline folder is located)

---

## Step 2: Start All Services with Docker

```bash
docker-compose up -d
```

**Wait for this to complete** (may take 1-2 minutes on first run)

---

## Step 3: Verify Services Are Running

```bash
docker-compose ps
```

You should see 3 services running: postgres, backend, frontend

---

## Step 4: Ingest Sample Data

### Option A: Ingest All Data Types (Recommended)

```bash
cd backend
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/heartbeat_events.csv heartbeat
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/uj_health_events.csv uj
```

### Option B: Using Batch Script (Windows)

If you're on Windows, you can also run:

```bash
cd ..
```

```bash
.\ingest_sample_data.bat
```

---

## Step 5: Access the Application

Open your web browser and go to:
- **Frontend Dashboard**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs

---

## Alternative: If You Want to Run Locally (Without Docker for Backend/Frontend)

### Step 1: Start Only Postgres

```bash
docker-compose up -d postgres
```

### Step 2: Setup Backend

```bash
cd backend
```

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

**Windows PowerShell:**
```powershell
$env:DATABASE_URL="postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db"
```

**Windows CMD:**
```cmd
set DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db
```

**Mac/Linux:**
```bash
export DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db
```

```bash
uvicorn app.main:app --reload
```

### Step 3: Setup Frontend (New Terminal)

Open a **NEW terminal window** and run:

```bash
cd "C:\Users\user\My Repo\Data-Pipeline\frontend"
```

```bash
npm install
```

```bash
npm start
```

---

## Useful Commands

### View Logs

```bash
docker-compose logs -f
```

### View Backend Logs Only

```bash
docker-compose logs -f backend
```

### View Frontend Logs Only

```bash
docker-compose logs -f frontend
```

### Stop All Services

```bash
docker-compose down
```

### Restart a Service

```bash
docker-compose restart backend
```

### Check Database

```bash
docker exec -it sigfox-postgres psql -U sigfox_user -d sigfox_db
```

Then in PostgreSQL prompt:
```sql
SELECT COUNT(*) FROM devices;
\q
```

---

## Troubleshooting Commands

### Check if Ports Are in Use

**Windows:**
```cmd
netstat -ano | findstr :8000
netstat -ano | findstr :3000
netstat -ano | findstr :5432
```

**Mac/Linux:**
```bash
lsof -i :8000
lsof -i :3000
lsof -i :5432
```

### Rebuild Docker Images

```bash
docker-compose build --no-cache
```

### Remove All Containers and Start Fresh

```bash
docker-compose down -v
docker-compose up -d
```

---

## Complete Command Sequence (Copy All at Once)

For the **easiest setup**, copy and paste these commands one by one:

```bash
cd "C:\Users\user\My Repo\Data-Pipeline"
```

```bash
docker-compose up -d
```

```bash
cd backend
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/heartbeat_events.csv heartbeat
```

```bash
python lambda_simulation/ingest_from_csv.py ../sample_data/uj_health_events.csv uj
```

**Then open browser to:** http://localhost:3000

---

## Notes

- Replace `"C:\Users\user\My Repo\Data-Pipeline"` with your actual path
- On Windows, use PowerShell or CMD
- On Mac/Linux, commands are the same except for path format
- Wait for each command to finish before running the next one
- If you see errors, check the troubleshooting section above

