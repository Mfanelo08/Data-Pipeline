# Sigfox Repeater Data Pipeline & Dashboard

A production-style data pipeline for ingesting, storing, and visualizing three types of Sigfox repeater data: Advanced Data, Heartbeat Data, and UJ Health Monitor Data.

## Architecture

The project consists of three main components:

1. **Ingestion Layer** - Lambda-simulation functions that process CSV files and insert data into Postgres
2. **Backend API** - FastAPI application providing REST endpoints for querying events and devices
3. **Frontend Dashboard** - React + TypeScript application for visualizing data

```
CSV files → Lambda-simulator functions → Postgres (Docker)
         → FastAPI backend → React/TS frontend
```

## Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for local development)

## Quick Start

### Using Docker Compose (Recommended)

1. **Start all services:**
   ```bash
   docker-compose up -d
   ```

2. **Wait for services to be ready** (Postgres needs a moment to initialize)

3. **Ingest sample data:**
   ```bash
   # From the backend directory
   cd backend
   python lambda_simulation/ingest_from_csv.py ../sample_data/advanced_events.csv advanced
   python lambda_simulation/ingest_from_csv.py ../sample_data/heartbeat_events.csv heartbeat
   python lambda_simulation/ingest_from_csv.py ../sample_data/uj_health_events.csv uj
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend Setup

1. **Create virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Postgres** (using Docker):
   ```bash
   docker-compose up -d postgres
   ```

4. **Set environment variable:**
   ```bash
   export DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db
   # On Windows: set DATABASE_URL=postgresql://sigfox_user:sigfox_pass@localhost:5432/sigfox_db
   ```

5. **Run the API:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start development server:**
   ```bash
   npm start
   ```

## Project Structure

```
Data-Pipeline/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── db.py                # Database connection
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── routers/
│   │   │   ├── events.py        # Event endpoints
│   │   │   └── devices.py       # Device endpoints
│   │   └── utils/
│   │       ├── decoders.py      # Hex data decoders
│   │       └── time_utils.py    # Time conversion utilities
│   ├── lambda_simulation/
│   │   ├── lambda_advanced.py   # Advanced data handler
│   │   ├── lambda_heartbeat.py # Heartbeat handler
│   │   ├── lambda_uj_health.py # UJ health handler
│   │   └── ingest_from_csv.py  # CSV ingestion script
│   ├── migrations/
│   │   └── init.sql            # Database schema
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Devices.tsx
│   │   │   └── DeviceDetail.tsx
│   │   ├── components/
│   │   │   ├── EventTable.tsx
│   │   │   ├── JsonView.tsx
│   │   │   └── TrendChart.tsx
│   │   ├── api/
│   │   │   └── client.ts        # API client
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── Dockerfile
│   └── package.json
├── sample_data/                # Sample CSV files
├── docker-compose.yml
└── README.md
```

## Database Schema

### Tables

1. **sf_repeater_events_advanced** - Advanced data events
2. **sf_repeater_events_heartbeat** - Heartbeat events
3. **sf_repeater_events_health_monitor** - UJ health monitor events
4. **devices** - Device tracking and metadata

All tables use JSONB fields (`decoded_json`) for flexible, schema-less decoded data that can evolve over time.

## API Endpoints

### Health
- `GET /api/health` - Health check

### Events
- `GET /api/events/advanced` - Get advanced events
- `GET /api/events/heartbeat` - Get heartbeat events
- `GET /api/events/health_monitor` - Get health monitor events

**Query Parameters:**
- `device` - Filter by device ID
- `from` - Start time (ISO format)
- `to` - End time (ISO format)
- `limit` - Maximum results (default: 100, max: 1000)
- `page` - Page number (default: 1)
- `fields` - Array of JSONB fields to extract

### Devices
- `GET /api/devices` - Get all devices
- `GET /api/devices/{device_id}` - Get specific device
- `GET /api/devices/{device_id}/timeline` - Get device timeline (all event types)

## Ingestion

### CSV Format

CSV files should have columns matching the event structure:

**Advanced Data:**
- `lqi`, `data`, `time`, `device`, `project`, `seqNumber`

**Heartbeat Data:**
- `batt`, `temp`, `time`, `device`, `project`, `seqNumber`

**UJ Health Data:**
- `data`, `time`, `device`, `project`, `seqNumber`

### Running Ingestion

```bash
cd backend
python lambda_simulation/ingest_from_csv.py <csv_file> [event_type]
```

The script will auto-detect event type from the `project` field if not specified.

## Frontend Features

1. **Dashboard Page**
   - Total event counts per type
   - Event rate trends (last 24 hours)
   - Latest events table

2. **Devices Page**
   - List of all devices
   - Event counts per device
   - Last seen timestamps

3. **Device Detail Page**
   - Device statistics
   - Battery voltage trends
   - Temperature trends
   - Combined timeline of all event types
   - Dynamic JSONB field visualization

## Development Notes

### Decoding Functions

The decoding functions in `backend/app/utils/decoders.py` are placeholder implementations. Replace them with actual decoding logic based on your Sigfox packet structure.

### JSONB Field Selection

The API supports filtering JSONB fields using the `fields` query parameter:

```
GET /api/events/advanced?fields=field_a&fields=field_b
```

This allows the frontend to request only the needed metrics, reducing payload size.

### Database Migrations

The initial schema is created via `backend/migrations/init.sql` when Postgres starts. For production, consider using a migration tool like Alembic.

## Troubleshooting

### Postgres Connection Issues

Ensure Postgres is running and the connection string is correct:
```bash
docker-compose ps  # Check if postgres is running
```

### Frontend Can't Connect to Backend

Check that:
1. Backend is running on port 8000
2. CORS is properly configured (should allow localhost:3000)
3. `REACT_APP_API_URL` environment variable is set correctly

### Ingestion Errors

Check:
1. CSV file format matches expected structure
2. Database is accessible
3. Required fields (device, time, seqNumber) are present

## Future Enhancements

- [ ] Missing sequence number detection
- [ ] Battery/temperature threshold alerts
- [ ] Map visualization with device locations
- [ ] Real-time event streaming
- [ ] Advanced filtering and search
- [ ] Export functionality (CSV, JSON)
- [ ] User authentication and authorization

## License

This project is for educational/demonstration purposes.

## Team Collaboration

This project is designed for team collaboration. Recommended workflow:

1. Use feature branches for new work
2. Create pull requests for code review
3. Merge to `develop` branch after approval
4. Periodically merge `develop` to `main` for releases

See `PROJECT_SPEC.md` for detailed collaboration guidelines.
