import json
from tools.s3_scanner import scan_s3_buckets
from evaluator.compliance_evaluator import evaluate_s3_compliance
from report.report_generator import generate_compliance_report

def lambda_handler(event, context):

    scan_results = scan_s3_buckets()
    findings = evaluate_s3_compliance(scan_results)
    report = generate_compliance_report(findings)

    return {
        "statusCode": 200,
        "body": json.dumps({
            "findings": findings,
            "ai_report": report
        })
    }