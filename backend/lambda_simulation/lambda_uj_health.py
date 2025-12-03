"""Lambda handler simulation for UJ Health Monitor Data events."""
import json
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models import HealthMonitorEvent
from app.utils.time_utils import unix_to_utc
from app.utils.decoders import decode_uj_health_hex
from app.db import SessionLocal


def handler(event: Dict[str, Any], db: Session = None) -> Dict[str, Any]:
    """
    Process a UJ Health Monitor Data event.
    
    Expected event format:
    {
        "data": "000000000000000090510000",
        "time": "1762951628",
        "device": "2ED4C9",
        "project": "ujdevicedata",
        "seqNumber": "1523"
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
        raw_data_hex = event.get("data", "")
        
        # Convert time
        time_utc = unix_to_utc(time_unix)
        
        # Decode hex data
        decoded_json = decode_uj_health_hex(raw_data_hex)
        
        # Create event record
        db_event = HealthMonitorEvent(
            device=device,
            seq_number=seq_number,
            time_unix=time_unix,
            time_utc=time_utc,
            raw_data_hex=raw_data_hex,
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
                {"device": device, "event_type": "uj", "time_utc": time_utc}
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

