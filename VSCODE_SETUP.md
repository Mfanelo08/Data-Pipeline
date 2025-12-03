# Running the Project in VS Code

This guide will help you set up and run the Sigfox Repeater Data Pipeline project in VS Code.

## Prerequisites

1. **VS Code** installed
2. **Docker Desktop** installed and running (for Docker Compose)
3. **Python 3.11+** (for local development)
4. **Node.js 18+** (for local development)

## Quick Start (Recommended: Docker Compose)

### Step 1: Open Project in VS Code

1. Open VS Code
2. File → Open Folder → Select `Data-Pipeline` folder
3. VS Code will detect Python and TypeScript files

### Step 2: Install Recommended Extensions

VS Code will prompt you to install recommended extensions, or install manually:
- **Python** (ms-python.python)
- **Pylance** (ms-python.vscode-pylance)
- **Docker** (ms-azuretools.vscode-docker)
- **ESLint** (dbaeumer.vscode-eslint)
- **Prettier** (esbenp.prettier-vscode)

### Step 3: Start Services with Docker Compose

**Option A: Using VS Code Terminal**
1. Open integrated terminal: `` Ctrl+` `` (or View → Terminal)
2. Run:
   ```bash
   docker-compose up -d
   ```

**Option B: Using VS Code Tasks**
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Tasks: Run Task"
3. Select "Docker: Start All Services"

**Option C: Using Docker Extension**
1. Install Docker extension if not already installed
2. Open Docker panel in sidebar
3. Right-click on `docker-compose.yml` → "Compose Up"

### Step 4: Verify Services Are Running

Check the terminal output or run:
```bash
docker-compose ps
```

You should see:
- `sigfox-postgres` - running
- `sigfox-backend` - running  
- `sigfox-frontend` - running

### Step 5: Ingest Sample Data

**Using VS Code Terminal:**
```bash
cd backend
python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
python lambda_simulation/ingest_from_csv.py ../sample_data/heartbeat_events.csv heartbeat
python lambda_simulation/ingest_from_csv.py ../sample_data/uj_health_events.csv uj
```

**Using VS Code Debugger:**
1. Go to Run and Debug panel (F5)
2. Select "Python: Ingest CSV (Advanced)" from dropdown
3. Press F5 to run
4. Repeat for Heartbeat and UJ Health configurations

### Step 6: Access the Application

- **Frontend Dashboard**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

---

## Alternative: Running Locally (Without Docker)

### Step 1: Start Only Postgres with Docker

```bash
docker-compose up -d postgres
```

### Step 2: Setup Python Backend

1. Open terminal in VS Code (`` Ctrl+` ``)
2. Navigate to backend:
   ```bash
   cd backend
   ```

3. Create virtual environment:
   ```bash
   python -m venv venv
   ```

4. Activate virtual environment:
   - **Windows**: `venv\Scripts\activate`
   - **Mac/Linux**: `source venv/bin/activate`

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

6. Set environment variable:
   - **Windows**: `$env:DATABASE_URL="postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db"`
   - **Mac/Linux**: `export DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db`

7. **Run Backend with Debugger:**
   - Press F5
   - Select "Python: FastAPI" configuration
   - Backend will start on http://localhost:8000

### Step 3: Setup React Frontend

1. Open a new terminal (split terminal: `` Ctrl+Shift+` ``)
2. Navigate to frontend:
   ```bash
   cd frontend
   ```

3. Install dependencies:
   ```bash
   npm install
   ```

4. Start development server:
   ```bash
   npm start
   ```
   Or use VS Code task: `Ctrl+Shift+P` → "Tasks: Run Task" → "Frontend: Start Dev Server"

---

## VS Code Features & Tips

### 1. Debugging

**Backend (Python):**
- Set breakpoints in Python files
- Press F5 to start debugging
- Use "Python: FastAPI" configuration
- Variables, call stack, and watch panels available

**Frontend (React/TypeScript):**
- Install "Debugger for Chrome" extension
- Create launch configuration for React debugging
- Or use browser DevTools (F12)

### 2. Integrated Terminal

- **Open**: `` Ctrl+` ``
- **Split**: `` Ctrl+Shift+` ``
- **New Terminal**: `` Ctrl+Shift+` `` (when terminal is open)

You can run multiple terminals:
- Terminal 1: Backend (uvicorn)
- Terminal 2: Frontend (npm start)
- Terminal 3: Docker commands

### 3. Docker Extension

- View running containers in sidebar
- View logs directly in VS Code
- Execute commands in containers
- Manage Docker Compose services

### 4. Python Environment

VS Code should auto-detect your virtual environment. If not:
1. Press `Ctrl+Shift+P`
2. Type "Python: Select Interpreter"
3. Choose `backend/venv/bin/python` (or `backend\venv\Scripts\python.exe` on Windows)

### 5. Code Formatting

- **Python**: Uses Black formatter (auto-formats on save)
- **TypeScript/React**: Uses Prettier (auto-formats on save)

### 6. Git Integration

- View changes in Source Control panel
- Commit and push directly from VS Code
- Use GitLens extension for enhanced Git features

---

## Common VS Code Workflows

### Viewing Logs

**Docker Logs:**
```bash
# In terminal
docker-compose logs -f backend
docker-compose logs -f frontend
```

**Or use VS Code Task:**
- `Ctrl+Shift+P` → "Tasks: Run Task" → "Docker: View Logs"

### Restarting Services

**Stop all:**
```bash
docker-compose down
```

**Start all:**
```bash
docker-compose up -d
```

**Restart specific service:**
```bash
docker-compose restart backend
```

### Database Access

**Using VS Code Terminal:**
```bash
docker exec -it sigfox-postgres psql -U sigfox_user -d sigfox_db
```

**Query examples:**
```sql
SELECT COUNT(*) FROM devices;
SELECT * FROM sf_repeater_events_advanced LIMIT 10;
```

### Running Tests (Future)

When you add tests:
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

---

## Troubleshooting in VS Code

### Issue: Python Extension Not Working

**Solution:**
1. Install Python extension
2. Select correct interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"
3. Reload VS Code window: `Ctrl+Shift+P` → "Developer: Reload Window"

### Issue: Terminal Not Finding Commands

**Solution:**
- Make sure you're in the correct directory
- Check PATH in terminal: `echo $PATH` (Mac/Linux) or `echo %PATH%` (Windows)
- Restart VS Code terminal

### Issue: Docker Commands Not Working

**Solution:**
- Verify Docker Desktop is running
- Check Docker extension is installed
- Try running commands in external terminal first

### Issue: Port Already in Use

**Solution:**
- Stop services: `docker-compose down`
- Find process using port:
  - Windows: `netstat -ano | findstr :8000`
  - Mac/Linux: `lsof -i :8000`
- Kill process or change port in docker-compose.yml

### Issue: Import Errors in Python

**Solution:**
- Make sure virtual environment is activated
- Install dependencies: `pip install -r requirements.txt`
- Check Python interpreter is set correctly
- Verify `PYTHONPATH` includes backend directory

---

## Recommended VS Code Settings

The project includes `.vscode/settings.json` with:
- Python interpreter path
- Formatting on save
- Linting configuration
- File exclusions

You can customize these in your workspace settings.

---

## Next Steps

1. ✅ Services running
2. ✅ Data ingested
3. ✅ Dashboard accessible
4. 🎯 Start developing!

**Happy Coding!** 🚀

