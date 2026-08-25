import os
import json
import pytest

from core.browser_manager import BrowserManager
from utils.logger import get_logger
from utils.failure_artifact import create_failure_artifact


SCREENSHOT_DIR = "screenshots"
TRACE_DIR = "traces"

EXECUTION_HISTORY_DIR = "failure_history"
EXECUTION_HISTORY_FILE = ("failure_history/execution_history.json")

def update_execution_history(test_name, passed):

    os.makedirs(EXECUTION_HISTORY_DIR, exist_ok=True)

    if os.path.exists(EXECUTION_HISTORY_FILE):
        with open(EXECUTION_HISTORY_FILE, "r", encoding="utf-8") as file:

            history = json.load(file)
    else:
        history = {}


    if test_name not in history:

        history[test_name] = {

            "total_runs": 0,

            "passed": 0,

            "failed": 0
        }


    history[test_name]["total_runs"] += 1

    if passed:
        history[test_name]["passed"] += 1

    else:
        history[test_name]["failed"] += 1


    with open(EXECUTION_HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

@pytest.fixture(scope="function")
def page(request):

    logger = get_logger("Fixture")

    logger.info("Creating browser session")

    browser_manager = BrowserManager()

    page = browser_manager.get_page()

    page.context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield page

    logger.info("Destroying browser session")

    test_failed = getattr(request.node, "rep_call", None)

    if test_failed and test_failed.failed:

        os.makedirs(TRACE_DIR, exist_ok=True)

        test_name = request.node.nodeid.replace("\\", "_")

        test_name = test_name.replace("/", "_")

        test_name = test_name.replace("::", "_")

        trace_path = os.path.join(TRACE_DIR, f"{test_name}.zip")

        screenshot_path = os.path.join(SCREENSHOT_DIR, f"{test_name}.png")

        try:

            page.context.tracing.stop(path=trace_path)

            logger.info(f"Trace saved: {trace_path}")

        except Exception as error:

            logger.error("Failed to save trace")

            logger.error(f"Error: {error}")

        try:

            artifact_path = create_failure_artifact(
                test_name,
                "failed",
                "browser",
                page.url,
                type(test_failed.longrepr).__name__,
                str(test_failed.longrepr),
                screenshot_path,
                trace_path
            )

            logger.info(f"Failure artifact saved: {artifact_path}")

        except Exception as error:

            logger.error("Failed to create failure artifact")

            logger.error(f"Error: {error}")

    else:

        page.context.tracing.stop()

    browser_manager.close_browser()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when != "call":
        return

    test_name = item.nodeid.replace("\\", "_")

    test_name = test_name.replace("/", "_")

    test_name = test_name.replace("::", "_")

    update_execution_history(test_name, not report.failed)


    if not report.failed:
        return

    page = item.funcargs.get("page")

    if page is None:
        return

    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    test_name = item.nodeid.replace("\\", "_")

    test_name = test_name.replace("/", "_")

    test_name = test_name.replace("::", "_")

    screenshot_path = os.path.join(SCREENSHOT_DIR, f"{test_name}.png")

    logger = get_logger("Screenshot")

    try:

        page.screenshot(path=screenshot_path, full_page=True)

        logger.info(f"Screenshot saved: {screenshot_path}")

    except Exception as error:

        logger.error("Failed to capture screenshot")

        logger.error(f"Error: {error}")