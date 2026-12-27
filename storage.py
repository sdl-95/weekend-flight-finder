import os
import json

from datetime import datetime, timezone
from uuid import uuid4
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient, ContentSettings

load_dotenv()


def save_raw(data, folder="raw"):

    client = BlobServiceClient(
        account_url=os.environ["AZURE_STORAGE_ACCOUNT_URL"],
        credential=DefaultAzureCredential()
    )

    now = datetime.now(timezone.utc)

    blob_name = f"{folder}/{now:%Y/%m/%d}/{uuid4()}.json"

    blob = client.get_blob_client(
        container=os.environ["AZURE_CONTAINER_NAME"],
        blob=blob_name
    )

    blob.upload_blob(
        json.dumps(data).encode("utf-8"),   #converts python dictionary into json
        overwrite=False,
        content_settings=ContentSettings(
            content_type="application/json"
        )
    )

    return blob_name

if __name__ == "__main__":

    sample = {
        "origin": "CPH",
        "destination": "Rome",
        "price": 85,
        "currency": "EUR"
    }

    print(save_raw(sample, folder="test"))