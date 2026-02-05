FIELD_LABELS = {
    "policyNumber": "Policy Number",
    "incidentDate": "date of incident",
    "estimatedDamage": "estimated damage amount",
    "claimType": "type of claim"
}

def generate_user_message(missing_fields):
    readable_fields = [FIELD_LABELS.get(field, field) for field in missing_fields]
    if not readable_fields:
        return "All necessary information has been extracted. The claim can be processed automatically."
    
    fields_text = ", ".join(readable_fields)

    return (
        f"To continue processing your insurance claim, "
        f"please  provide the following information: {fields_text}."
    )
    