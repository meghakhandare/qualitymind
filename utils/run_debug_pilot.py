import json

from utils.failure_ai.failure_ai_analyzer import analyze_failure


FAILURE_ARTIFACT = (
    "failure_artifacts/"
    "01_element_not_visible_element_not_visible.json"
)


def main():

    with open(FAILURE_ARTIFACT, "r", encoding="utf-8") as file:
        failure_artifact = json.load(file)

    result = analyze_failure(failure_artifact)

    print()
    print("========== DEBUGPILOT AI ANALYSIS ==========")
    print()

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":

    main()