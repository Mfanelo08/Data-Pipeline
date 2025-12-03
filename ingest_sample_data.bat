@echo off
REM Script to ingest all sample data files on Windows

echo Ingesting sample data files...

cd backend

echo Ingesting advanced events...
python lambda_simulation/ingest_from_csv.py ..\sample_data\advanced_events.csv advanced

echo Ingesting heartbeat events...
python lambda_simulation/ingest_from_csv.py ..\sample_data\heartbeat_events.csv heartbeat

echo Ingesting UJ health events...
python lambda_simulation/ingest_from_csv.py ..\sample_data\uj_health_events.csv uj

echo Done! All sample data has been ingested.

