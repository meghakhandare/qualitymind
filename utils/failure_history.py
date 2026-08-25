import json
import os
from datetime import datetime

FAILURE_HISTORY_FILE = "failure_history/failure_history.json"


def save_failure_history(test_name, failure_category, failure_fingerprint, error_message):

    os.makedirs("failure_history", exist_ok=True)

    if os.path.exists(FAILURE_HISTORY_FILE):

        with open(FAILURE_HISTORY_FILE, "r", encoding="utf-8") as file:

            history = json.load(file)

    else:

        history = {}


    if failure_fingerprint not in history:

        history[failure_fingerprint] = {

            "failure_category": failure_category,

            "occurrence_count": 0,

            "total_executions": 0,

            "first_seen": datetime.now().isoformat(),

            "last_seen": datetime.now().isoformat(),

            "tests": [],

            "error_message": error_message
        }


    history[failure_fingerprint]["occurrence_count"] += 1

    history[failure_fingerprint]["last_seen"] = (
        datetime.now().isoformat()
    )


    if test_name not in history[failure_fingerprint]["tests"]:

        history[failure_fingerprint]["tests"].append(
            test_name
        )


    with open(FAILURE_HISTORY_FILE, "w", encoding="utf-8") as file:

        json.dump(history, file, indent=4)