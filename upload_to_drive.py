"""Upload the scraped CSV to the reporting Google Drive folder.

Run by the workflow after shopify_reviews_2.py. Reads the file name from the
CSV_FILENAME environment variable; updates the file if one with the same name
already exists in the folder, otherwise creates it.
"""

import os
import sys

from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive

FOLDER_ID = "15gVrByonzFvBMGxJ4NUvVXzCgEUVB1Se"


def main() -> int:
    csv_filename = os.getenv("CSV_FILENAME")
    if not csv_filename or not os.path.exists(csv_filename):
        print(f"Error: CSV file not found or filename not provided: {csv_filename}")
        return 1

    gauth = GoogleAuth()
    gauth.LoadServiceConfigSettings()
    gauth.AuthFromServiceAccount()
    drive = GoogleDrive(gauth)

    print(f"Uploading: {csv_filename} to Google Drive folder {FOLDER_ID}")
    file_list = drive.ListFile({"q": f"'{FOLDER_ID}' in parents and trashed=false"}).GetList()
    existing_file_id = next((f["id"] for f in file_list if f["title"] == csv_filename), None)

    if existing_file_id:
        file_to_upload = drive.CreateFile({"id": existing_file_id})
        action = "Updated"
    else:
        file_to_upload = drive.CreateFile({"title": csv_filename, "parents": [{"id": FOLDER_ID}]})
        action = "Created"
    file_to_upload.SetContentFile(csv_filename)
    file_to_upload.Upload()
    print(f"{action}: {csv_filename}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
