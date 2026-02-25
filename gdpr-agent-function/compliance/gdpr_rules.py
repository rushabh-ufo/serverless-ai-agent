GDPR_RULES = [
    {
        "control_id": "GDPR-ART-32-ENCRYPTION",
        "description": "Personal data must be encrypted at rest",
        "field": "encryption_enabled",
        "expected": True,
        "severity": "HIGH"
    },
    {
        "control_id": "GDPR-ART-32-PUBLIC-ACCESS",
        "description": "Personal data must not be publicly accessible",
        "field": "public_access_blocked",
        "expected": True,
        "severity": "CRITICAL"
    },
    {
        "control_id": "GDPR-ART-5-DATA-INTEGRITY",
        "description": "Versioning should be enabled for data integrity",
        "field": "versioning_enabled",
        "expected": True,
        "severity": "MEDIUM"
    }
]