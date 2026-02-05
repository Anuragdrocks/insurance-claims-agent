import re
def extract_fields(text):
    fields = {}

    # policy number (common formats)
    policy_match = re.search(r"POLICY NUMBER[:\s]*([A-Z0-9\-]+)", text, re.IGNORECASE)
    fields["policyNumber"] = policy_match.group(1) if policy_match else None

    # Incident / Loss Date
    date_match = re.search(r"DATE OF LOSS[:\s]*([0-9]{2}/[0-9]{2}/[0-9]{4})", text, re.IGNORECASE)
    fields["incidentDate"] = date_match.group(1) if date_match else None

    # Estimated Damage
    damage_match = re.search(r"ESTIMATED AMOUNT[:\s]*\$?([0-9,]+)", text, re.IGNORECASE)
    fields["estimatedDamage"] = damage_match.group(1) if damage_match else None

    # Claim Type (basic inference)
    if "INJURED" in text.upper():
        fields["claimType"] = "Injury"
    else:
        fields["claimType"] = "Vehicle Damage"

    # Description (limit size)
    description_match = re.search(r"DESCRIPTION OF ACCIDENT(.+?)INSURED VEHICLE", text, re.IGNORECASE | re.DOTALL)
    fields["description"] = description_match.group(1).strip() if description_match else None
    return fields