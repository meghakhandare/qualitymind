import json

FLAKY_THRESHOLD = 0.20


def calculate_flakiness(history_file):

    with open(history_file, "r", encoding="utf-8") as file:

        history = json.load(file)

    results = []

    for test_name, data in history.items():

        total_runs = data.get("total_runs", 0)

        passed = data.get("passed", 0)

        failed = data.get("failed", 0)

        failure_rate = 0

        if total_runs > 0:

            failure_rate = failed / total_runs

        is_flaky = failure_rate >= FLAKY_THRESHOLD

        results.append(
            {
                "test_name": test_name,
                "total_runs": total_runs,
                "passed": passed,
                "failed": failed,
                "failure_rate": failure_rate,
                "is_flaky": is_flaky
            }
        )

    return results


def get_flakiness_report(history_file):

    results = calculate_flakiness(history_file)

    for result in results:

        print("====================================")

        print(
            f"Test: {result['test_name']}"
        )

        print(
            f"Total Runs: {result['total_runs']}"
        )

        print(
            f"Passed: {result['passed']}"
        )

        print(
            f"Failed: {result['failed']}"
        )

        print(
            f"Failure Rate: {result['failure_rate'] * 100:.1f}%"
        )

        print(
            f"Flaky: {'YES' if result['is_flaky'] else 'NO'}"
        )

    print("====================================")


if __name__ == "__main__":

    get_flakiness_report(
        "failure_history/execution_history.json"
    )