import os
import time
import boto3
from dotenv import load_dotenv

load_dotenv()

BUCKET_NAME = 's3-interop-tester-kw-2026'
TEST_FILE = 'payload.txt'
DOWNLOAD_FILE = 'downloaded_payload.txt'

def get_s3_client():
    """Dynamically initializes the boto3 client based on .env configuration."""
    endpoint_url = os.getenv('S3_ENDPOINT_URL')
    
    # Check if a custom endpoint was provided
    if endpoint_url and endpoint_url.strip():
        print(f"[System] Custom endpoint detected. Routing traffic to: {endpoint_url}")
        return boto3.client(
            's3',
            endpoint_url=endpoint_url,
            aws_access_key_id=os.getenv('S3_ACCESS_KEY'),
            aws_secret_access_key=os.getenv('S3_SECRET_KEY'),
            region_name=os.getenv('S3_REGION')
        )
    else:
        print("[System] No custom endpoint detected. Routing traffic to default AWS S3.")
        return boto3.client(
            's3',
            aws_access_key_id=os.getenv('S3_ACCESS_KEY'),
            aws_secret_access_key=os.getenv('S3_SECRET_KEY'),
            region_name=os.getenv('S3_REGION')
        )

def run_performance_test():
    print(f"\nInitiating Universal S3 API Interoperability Test on: {BUCKET_NAME}...\n")
    s3_client = get_s3_client()
    
    # 1. Generate a dummy payload file locally
    with open(TEST_FILE, 'w') as f:
        f.write("Universal S3 Interoperability Test Payload. " * 50)
    print(f"[API: Local] Created test payload file.")

    try:
        # 2. Test Upload (PutObject API) and measure latency
        start_time = time.time()
        s3_client.upload_file(TEST_FILE, BUCKET_NAME, TEST_FILE)
        upload_time = time.time() - start_time
        print(f"[API: PutObject] Upload successful! Latency: {upload_time:.4f} seconds")

        # 3. Test Download (GetObject API) and measure latency
        start_time = time.time()
        s3_client.download_file(BUCKET_NAME, TEST_FILE, DOWNLOAD_FILE)
        download_time = time.time() - start_time
        print(f"[API: GetObject] Download successful! Latency: {download_time:.4f} seconds")

        # 4. Test Deletion (DeleteObject API)
        s3_client.delete_object(Bucket=BUCKET_NAME, Key=TEST_FILE)
        print(f"[API: DeleteObject] Successfully wiped file from bucket.")

    except Exception as e:
        print(f"❌ An API error occurred: {e}")

    finally:
        # 5. Clean up the local files
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)
        if os.path.exists(DOWNLOAD_FILE):
            os.remove(DOWNLOAD_FILE)
        print("\n✅ Test complete. Local environment cleaned up.\n")

if __name__ == "__main__":
    run_performance_test()