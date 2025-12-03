"""Lambda handler simulation for Heartbeat Data events."""
import json
from typing import Dict, Any
from sqlalchemy.orm import Session
from decimal import Decimal
from app.models import HeartbeatEvent
from app.utils.time_utils import unix_to_utc
from app.db import SessionLocal


def handler(event: Dict[str, Any], db: Session = None) -> Dict[str, Any]:
    """
    Process a Heartbeat Data event.
    
    Expected event format:
    {
        "batt": "11.71",
        "temp": "54.90",
        "time": "1762951480",
        "device": "216D91C",
        "project": "CW SigFox NBX Status",
        "seqNumber": "1448"
    }
    """
    if db is None:
        db = SessionLocal()
    
    try:
        # Validate required fields
        if "device" not in event or "time" not in event or "seqNumber" not in event:
            raise ValueError("Missing required fields: device, time, or seqNumber")
        
        # Extract and convert fields
        device = str(event["device"])
        time_unix = int(event["time"])
        seq_number = int(event["seqNumber"])
        
        # Parse optional numeric fields
        battery_v = None
        if "batt" in event and event["batt"]:
            try:
                battery_v = Decimal(str(event["batt"]))
            except (ValueError, TypeError):
                pass
        
        temperature = None
        if "temp" in event and event["temp"]:
            try:
                temperature = Decimal(str(event["temp"]))
            except (ValueError, TypeError):
                pass
        
        # Convert time
        time_utc = unix_to_utc(time_unix)
        
        # Create decoded_json with additional metadata
        decoded_json = {}
        if battery_v is not None:
            decoded_json["battery_voltage"] = float(battery_v)
        if temperature is not None:
            decoded_json["temperature_celsius"] = float(temperature)
            # Add temperature warning if needed
            if temperature > Decimal("50"):
                decoded_json["temperature_warning"] = True
        
        # Create event record
        db_event = HeartbeatEvent(
            device=device,
            seq_number=seq_number,
            time_unix=time_unix,
            time_utc=time_utc,
            battery_v=battery_v,
            temperature=temperature,
            decoded_json=decoded_json
        )
        
        db.add(db_event)
        db.commit()
        db.refresh(db_event)
        
        # Upsert device
        from app.db import engine
        from sqlalchemy import text
        with engine.begin() as conn:
            conn.execute(
                text("SELECT upsert_device(:device, :event_type, :time_utc)"),
                {"device": device, "event_type": "heartbeat", "time_utc": time_utc}
            )
        
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Event processed successfully",
                "event_id": str(db_event.id)
            })
        }
    
    except Exception as e:
        db.rollback()
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }
    
    finally:
        if db is not None:
            db.close()

