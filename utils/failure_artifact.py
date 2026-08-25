import json
import os
from datetime import datetime

from utils.failure_classifier import classify_failure
from utils.failure_fingerprint import generate_failure_fingerprint
from utils.failure_history import save_failure_history

FAILURE_ARTIFACT_DIR = "failure_artifacts"

def create_failure_artifact(test_name, status, browser, url, error_type, error_message, screenshot_path, trace_path):

    os.makedirs(FAILURE_ARTIFACT_DIR, exist_ok=True)

    failure_category = classify_failure(error_message, error_type)

    failure_fingerprint = generate_failure_fingerprint(failure_category, error_message)

    save_failure_history(test_name, failure_category, failure_fingerprint, error_message)

    artifact = {

        "test_name": test_name,

        "status": status,

        "timestamp": datetime.now().isoformat(),

        "environment": {
            "browser": browser,
            "platform": "Windows"
        },

        "test": {
            "url": url
        },

       "failure": {
            "error_type": error_type,
            "error_category": failure_category,
            "failure_fingerprint": failure_fingerprint,
            "error_message": error_message
        },

        "artifacts": {
            "screenshot": screenshot_path,
            "trace": trace_path,
            "log": "logs/test_execution.log"
        }
    }

    artifact_name = test_name.replace("\\","_")

    artifact_name = artifact_name.replace("/","_")

    artifact_name = artifact_name.replace("::","_")

    artifact_path = os.path.join(
        FAILURE_ARTIFACT_DIR,
        f"{artifact_name}.json"
    )

    with open(artifact_path, "w", encoding="utf-8") as file:

        json.dump(artifact, file, indent=4)

    return artifact_path