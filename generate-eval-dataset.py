#!/usr/bin/env python3
"""Generate a Bedrock Evaluations JSONL dataset from Amazon Bedrock Flows.

This script belongs to the Flow-based prototype, not the AgentCore managed
harness. Use a test JSON containing flowInputNode.nodeName and tests[].
"""

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any

import boto3

LOGGER = logging.getLogger(__name__)


def invoke_flow_once(
    client: Any,
    flow_identifier: str,
    flow_alias_identifier: str,
    input_node_name: str,
    prompt: str,
    enable_trace: bool = False,
) -> dict[str, Any]:
    """Invoke a Flow and collect its output, execution ID, and optional traces."""
    response = client.invoke_flow(
        flowIdentifier=flow_identifier,
        flowAliasIdentifier=flow_alias_identifier,
        enableTrace=enable_trace,
        inputs=[{
            "nodeName": input_node_name,
            "nodeOutputName": "document",
            "content": {"document": prompt},
        }],
    )

    output = None
    traces = []
    execution_id = response.get("executionId")
    for event in response.get("responseStream", []):
        if "flowTraceEvent" in event and enable_trace:
            traces.append(event["flowTraceEvent"])
        if "flowOutputEvent" in event:
            output = event["flowOutputEvent"].get("content", {}).get("document")
        elif "flowMultiTurnInputRequestEvent" in event:
            output = event["flowMultiTurnInputRequestEvent"].get("content", {}).get("document")
        elif "flowCompletionEvent" in event:
            completion = event["flowCompletionEvent"]
            if completion.get("completionReason") == "INPUT_REQUIRED":
                LOGGER.info("Flow requested another turn")
        elif "internalServerException" in event or "validationException" in event:
            raise RuntimeError(f"Flow returned an error event: {event}")

    if output is None:
        raise RuntimeError("Flow returned no output")
    text = output if isinstance(output, str) else json.dumps(output, ensure_ascii=False)
    return {
        "executionId": execution_id,
        "final_output_text": text,
        "final_output_raw": output,
        "trace": traces,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a Bedrock Evaluations BYOI JSONL dataset from a Bedrock Flow."
    )
    parser.add_argument("--tests-json", required=True)
    parser.add_argument("--flow-id", required=True)
    parser.add_argument("--flow-alias-id", required=True)
    parser.add_argument("--model-identifier", default="my-flow-app")
    parser.add_argument("--out-jsonl", default="output_eval_dataset.jsonl")
    parser.add_argument("--region", default="us-east-1")
    parser.add_argument("--enable-trace", action="store_true")
    args = parser.parse_args()

    suite = json.loads(Path(args.tests_json).read_text(encoding="utf-8"))
    node = suite.get("flowInputNode", {}).get("nodeName")
    tests = suite.get("tests")
    if not node or not isinstance(tests, list) or not tests:
        parser.error("Tests JSON must contain flowInputNode.nodeName and a nonempty tests list")

    client = boto3.Session(region_name=args.region).client("bedrock-agent-runtime")
    output_path = Path(args.out_jsonl)
    successes = 0
    with output_path.open("w", encoding="utf-8") as output_file:
        for index, test in enumerate(tests, 1):
            test_id = test.get("id", f"test-{index}")
            prompt = test.get("prompt", "")
            reference = test.get("expected", "")
            if not isinstance(prompt, str) or not prompt.strip():
                response_text = "[FLOW_ERROR] Invalid or empty test prompt"
            else:
                try:
                    result = invoke_flow_once(
                        client, args.flow_id, args.flow_alias_id,
                        node, prompt, args.enable_trace,
                    )
                    response_text = result["final_output_text"]
                    successes += 1
                except Exception as exc:
                    LOGGER.error("Flow invocation failed for %s: %s", test_id, type(exc).__name__)
                    response_text = f"[FLOW_ERROR] {type(exc).__name__}: Flow invocation failed"

            record = {
                "prompt": prompt,
                "referenceResponse": reference,
                "modelResponses": [{
                    "response": response_text,
                    "modelIdentifier": args.model_identifier,
                }],
            }
            output_file.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(f"{test_id}: wrote evaluation record", file=sys.stderr)

    print(f"Wrote {len(tests)} records to {output_path} ({successes} successful calls).")
    return 0 if successes == len(tests) else 1


if __name__ == "__main__":
    raise SystemExit(main())
