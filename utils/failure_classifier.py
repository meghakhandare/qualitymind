

def classify_failure(error_message, error_type):

    if error_type == "TimeoutError":
        return "LOCATOR_TIMEOUT"

    if "TimeoutError" in error_message:
        return "LOCATOR_TIMEOUT"

    if error_type == "AssertionError":
        return "ASSERTION_FAILURE"

    if "net::ERR_" in error_message:
        return "NETWORK_FAILURE"

    if "Target page, context or browser has been closed" in error_message:
        return "BROWSER_FAILURE"

    if "404" in error_message:
        return "APPLICATION_NOT_FOUND"

    return "UNKNOWN_FAILURE"