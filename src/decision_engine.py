def decide_next_step(missing_fields):
    if not missing_fields:
        return {
            "status": "COMPLETE",
            "action": "AUTO_PROCESS",
            "message": "Claims can be processes automatically."
        }
    
    return {
        "status": "INCOMPLETE",
        "action": "REQUEST_INFORMATION",
        "missingFields": missing_fields,
        "message": "Additional information is required to process the claim."
    }