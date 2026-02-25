import boto3
from config import AWS_REGION

def scan_s3_buckets():
    s3 = boto3.client("s3", region_name=AWS_REGION)

    results = []

    buckets = s3.list_buckets()["Buckets"]

    for bucket in buckets:
        bucket_name = bucket["Name"]

        bucket_info = {
            "bucket_name": bucket_name,
            "encryption_enabled": False,
            "public_access_blocked": False,
            "versioning_enabled": False,
        }

        # Check encryption
        try:
            s3.get_bucket_encryption(Bucket=bucket_name)
            bucket_info["encryption_enabled"] = True
        except Exception:
            bucket_info["encryption_enabled"] = False

        # Check public access block
        try:
            pab = s3.get_public_access_block(Bucket=bucket_name)
            bucket_info["public_access_blocked"] = all(
                pab["PublicAccessBlockConfiguration"].values()
            )
        except Exception:
            bucket_info["public_access_blocked"] = False

        # Check versioning
        try:
            versioning = s3.get_bucket_versioning(Bucket=bucket_name)
            bucket_info["versioning_enabled"] = (
                versioning.get("Status") == "Enabled"
            )
        except Exception:
            bucket_info["versioning_enabled"] = False

        results.append(bucket_info)

    return results