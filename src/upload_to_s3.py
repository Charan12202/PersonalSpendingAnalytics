import boto3

BUCKET_NAME = "charan-personal-spending-data"
FILE_PATH = "data/cleaned_transactions.csv"
S3_KEY = "cleaned/cleaned_transactions.csv"

s3 = boto3.client("s3")

s3.upload_file(
    FILE_PATH,
    BUCKET_NAME,
    S3_KEY
)

print(f"Uploaded {FILE_PATH} to s3://{BUCKET_NAME}/{S3_KEY}")