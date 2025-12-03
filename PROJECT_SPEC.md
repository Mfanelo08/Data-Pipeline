# Sigfox Repeater Data Pipeline & Dashboard – Project Specification

This document contains the complete project specification. See README.md for setup and usage instructions.

## Project Overview

You will collaboratively design and implement a miniature production-style data pipeline for three types of Sigfox repeater data:

- Advanced Data
- Heartbeat Data
- UJ Health Monitor Data

In production, these arrive via AWS EventBridge → Lambda → Postgres, but for this project, you will simulate Lambda handlers locally and ingest CSVs that represent real event payloads.

## Example Input Data

Each CSV row represents one event.

### (1) Sigfox Advanced Data

```json
{
  "lqi": "Good",
  "data": "013615020200300000006b1c",
  "time": "1762951459",
  "device": "2B97E71",
  "project": "CW SigFox NBX Data Advanced",
  "seqNumber": "2426"
}
```

### (2) Heartbeat Data

```json
{
  "batt": "11.71",
  "temp": "54.90",
  "time": "1762951480",
  "device": "216D91C",
  "project": "CW SigFox NBX Status",
  "seqNumber": "1448"
}
```

### (3) UJ Health Data

```json
{
  "data": "000000000000000090510000",
  "time": "1762951628",
  "device": "2ED4C9",
  "project": "ujdevicedata",
  "seqNumber": "1523"
}
```

## High-Level Architecture

**Production Concept (for realism):**
```
EventBridge → Routing Rules → Lambda A/B/C → Postgres → FastAPI → React Dashboard
```

**For This Project (your implementation):**
```
CSV files → Lambda-simulator functions → Postgres (Docker)
         → FastAPI backend → React/TS frontend
```

## Database Design

See `backend/migrations/init.sql` for the complete schema. Key tables:

- `sf_repeater_events_advanced`
- `sf_repeater_events_heartbeat`
- `sf_repeater_events_health_monitor`
- `devices`

All tables use JSONB for flexible decoded data storage.

## Acceptance Criteria

✅ **Ingestion works**
- Running `ingest_from_csv.py` loads all events into Postgres
- Devices table updates automatically & correctly

✅ **Backend works**
- All endpoints return valid JSON
- Filtering by device/time works
- JSONB fields are available and queryable

✅ **Frontend works**
- Device list + device detail views render data
- Trends & charts use real data
- JSONB fields are visualised dynamically

✅ **Documentation**
- README describes how to run ingestion, API, frontend
- Architecture choices are explained

## Team Structure & Collaborative Workflow

See README.md for collaboration guidelines and Git workflow recommendations.

