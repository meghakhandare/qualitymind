import hashlib
import re


def generate_failure_fingerprint(error_category, error_message):

    normalized_message = error_message

    normalized_message = re.sub(r"0x[0-9A-Fa-f]+", "0xADDRESS", normalized_message)

    locator_match = re.search(r'waiting for locator\("([^"]+)"\)', normalized_message)

    if locator_match:

        normalized_message = (f"locator:{locator_match.group(1)}")

    fingerprint_source = (f"{error_category}:" f"{normalized_message}")

    fingerprint = hashlib.sha256(fingerprint_source.encode("utf-8")).hexdigest()

    return fingerprint[:12]