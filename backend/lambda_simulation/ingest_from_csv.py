"""Script to ingest events from CSV files."""
import csv
import json
import sys
import os
from pathlib import Path

# Add parent directory to path to import app modules
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

# Change to backend directory to ensure imports work
os.chdir(backend_dir)

from lambda_simulation.lambda_advanced import handler as advanced_handler
from lambda_simulation.lambda_heartbeat import handler as heartbeat_handler
from lambda_simulation.lambda_uj_health import handler as uj_handler
from app.db import SessionLocal


def detect_event_type(row: dict) -> str:
    """Detect event type from CSV row."""
    project = row.get("project", "").lower()
    
    if "advanced" in project:
        return "advanced"
    elif "status" in project:
        return "heartbeat"
    elif "uj" in project:
        return "uj"
    else:
        # Try to infer from fields
        if "lqi" in row and "data" in row:
            return "advanced"
        elif "batt" in row or "temp" in row:
            return "heartbeat"
        elif "data" in row and "uj" in project:
            return "uj"
        else:
            raise ValueError(f"Cannot determine event type for row: {row}")


def ingest_csv(csv_path: str, event_type: str = None):
    """
    Ingest events from a CSV file.
    
    Args:
        csv_path: Path to CSV file (can be relative or absolute)
        event_type: Optional event type override ('advanced', 'heartbeat', 'uj')
    """
    # Resolve CSV path to absolute path before changing directory
    csv_path_abs = Path(csv_path).resolve()
    
    db = SessionLocal()
    
    try:
        with open(csv_path_abs, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            processed = 0
            errors = 0
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                try:
                    # Detect event type if not provided
                    if event_type is None:
                        detected_type = detect_event_type(row)
                    else:
                        detected_type = event_type
                    
                    # Convert CSV row to event dict
                    event = {}
                    for key, value in row.items():
                        # Handle JSON fields
                        if key in ["data", "decoded_json"] and value:
                            event[key] = value
                        else:
                            event[key] = value.strip() if value else None
                    
                    # Route to appropriate handler
                    if detected_type == "advanced":
                        result = advanced_handler(event, db)
                    elif detected_type == "heartbeat":
                        result = heartbeat_handler(event, db)
                    elif detected_type == "uj":
                        result = uj_handler(event, db)
                    else:
                        raise ValueError(f"Unknown event type: {detected_type}")
                    
                    # Check result
                    if result.get("statusCode") == 200:
                        processed += 1
                    else:
                        print(f"Error processing row {row_num}: {result.get('body')}")
                        errors += 1
                
                except Exception as e:
                    print(f"Error processing row {row_num}: {str(e)}")
                    errors += 1
                    continue
            
            print(f"\nIngestion complete!")
            print(f"Processed: {processed}")
            print(f"Errors: {errors}")
            print(f"Total rows: {processed + errors}")
    
    except FileNotFoundError:
        print(f"Error: CSV file not found: {csv_path_abs}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ingest_from_csv.py <csv_file> [event_type]")
        print("  csv_file: Path to CSV file")
        print("  event_type: Optional - 'advanced', 'heartbeat', or 'uj'")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    event_type = sys.argv[2] if len(sys.argv) > 2 else None
    
    ingest_csv(csv_file, event_type)

