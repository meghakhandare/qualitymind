import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from utils.failure_ai.failure_ai_schema import FailureAnalysis

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-5.5"


def analyze_failure(failure_artifact):

    prompt = f"""
You are DebugPilot, an AI failure analyzer for an automated testing framework.

Analyze the following test failure.

TEST INFORMATION

Test Name:
{failure_artifact["test_name"]}

Status:
{failure_artifact["status"]}

URL:
{failure_artifact["test"]["url"]}


ENVIRONMENT

Browser:
{failure_artifact["environment"]["browser"]}

Platform:
{failure_artifact["environment"]["platform"]}


FAILURE

Error Type:
{failure_artifact["failure"]["error_type"]}

Failure Category:
{failure_artifact["failure"]["error_category"]}

Error Message:
{failure_artifact["failure"]["error_message"]}


AVAILABLE ARTIFACTS

Screenshot:
{failure_artifact["artifacts"]["screenshot"]}

Trace:
{failure_artifact["artifacts"]["trace"]}

Log:
{failure_artifact["artifacts"]["log"]}


TASK

Determine the most likely root cause of the failure.

Use the available failure information as evidence.

Provide practical recommendations for fixing the failure.

Do not invent evidence that is not present in the supplied information.

Provide a confidence level based on the strength of the evidence.
"""

    response = client.responses.parse(
        model=MODEL,
        input=prompt,
        text_format=FailureAnalysis
    )

    result = response.output_parsed

    return result