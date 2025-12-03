"""Decoding functions for hex data."""
from typing import Dict, Any


def decode_advanced_hex(data_hex: str) -> Dict[str, Any]:
    """
    Decode advanced data hex string.
    
    Example: "013615020200300000006b1c"
    This is a placeholder decoder - replace with actual decoding logic.
    """
    if not data_hex or len(data_hex) < 2:
        return {"raw_length": len(data_hex) if data_hex else 0}
    
    decoded = {
        "raw_length": len(data_hex),
        "field_a": int(data_hex[0:2], 16) if len(data_hex) >= 2 else 0,
        "field_b": int(data_hex[2:4], 16) if len(data_hex) >= 4 else 0,
    }
    
    # Add more decoding logic as needed
    if len(data_hex) >= 6:
        decoded["field_c"] = int(data_hex[4:6], 16)
    if len(data_hex) >= 8:
        decoded["field_d"] = int(data_hex[6:8], 16)
    
    return decoded


def decode_uj_health_hex(data_hex: str) -> Dict[str, Any]:
    """
    Decode UJ Health Monitor hex string.
    
    Example: "000000000000000090510000"
    This is a placeholder decoder - replace with actual decoding logic.
    """
    if not data_hex or len(data_hex) < 2:
        return {"raw_length": len(data_hex) if data_hex else 0}
    
    decoded = {
        "raw_length": len(data_hex),
        "status_byte": int(data_hex[0:2], 16) if len(data_hex) >= 2 else 0,
    }
    
    # Add more decoding logic as needed
    if len(data_hex) >= 4:
        decoded["health_code"] = int(data_hex[2:4], 16)
    if len(data_hex) >= 8:
        decoded["metric_1"] = int(data_hex[4:8], 16)
    
    return decoded

