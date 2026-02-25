import boto3
import json
from config import AWS_REGION

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")

model_id = "amazon.titan-text-express-v1"


def generate_compliance_report(findings):

    prompt = f"""
You are a senior GDPR compliance auditor.

Analyze the following AWS S3 compliance findings.

Provide:
1. Overall risk posture
2. Business impact explanation
3. Prioritized remediation steps
4. Executive summary

Findings:
{json.dumps(findings, indent=2)}
"""

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1000,
        "temperature": 0.2,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = bedrock.invoke_model(
        modelId=MODEL_ID,
        body=json.dumps(body)
    )

    response_body = json.loads(response["body"].read())

    return response_body["content"][0]["text"]