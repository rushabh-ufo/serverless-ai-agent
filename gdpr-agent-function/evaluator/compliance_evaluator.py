from compliance.gdpr_rules import GDPR_RULES

def evaluate_s3_compliance(scan_results):
    findings = []

    for bucket in scan_results:
        for rule in GDPR_RULES:
            if bucket[rule["field"]] != rule["expected"]:
                findings.append({
                    "bucket_name": bucket["bucket_name"],
                    "control_id": rule["control_id"],
                    "description": rule["description"],
                    "severity": rule["severity"],
                    "status": "NON_COMPLIANT"
                })

    return findings