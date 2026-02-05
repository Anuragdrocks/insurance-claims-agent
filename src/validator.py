MANDATORY_FIELDS = [
    "policyNumber",
    "incidentDate",
    "description",
    "estimatedDamage",
    "claimType"
]

def find_missing_fields(fields):
    missing = []
    for field in MANDATORY_FIELDS:
        if not fields.get(field):
            missing.append(field)
    return missing

