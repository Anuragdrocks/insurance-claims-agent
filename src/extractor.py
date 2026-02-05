import re

def extract_fields(text):
    fields = {}
    
    # POLICY NUMBER
    policy_match = re.search(r"Policy Number:\s*([A-Z0-9\-]+)", text)
    fields["policyNumber"] = policy_match.group(1) if policy_match else None

    # DATE OF LOSS
    date_match = re.search(r"Date of Loss:\s*([0-9/]+)", text)
    fields["incidentDate"] = date_match.group(1) if date_match else None

    # DESCRIPTION OF ACCIDENT
    desc_match = re.search(r"DESCRIPTION OF ACCIDENT\s*(.*)", text, re.DOTALL)
    if desc_match:
        description = desc_match.group(1).strip()
        description = description.replace("(ACORD 101, Additional Remarks Schedule, may be attached if more space is required)", ""
        ).strip()
        fields["description"] = description if description else None
    else:
        fields["description"] = None
    

    
    # ESTIMATED DAMAGE
    est_match = re.search(r"ESTIMATED AMOUNT[:\s]*\$?([0-9,]+)", text)
    fields["estimatedDamage"] = (int(est_match.group(1).replace(",", "")) if est_match else None)

    #CLAIM TYPE
    if "INJURED" in text.upper():
        fields["claimType"] = "Injury"
    else:
        fields["claimType"] = "vehicle"

    return fields