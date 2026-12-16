"""AWS Lambda handler for NovaMart bug reports via AgentCore Gateway.

The Gateway forwards tool arguments as a plain JSON object:
    {"description": "...", "stepsToReproduce": "...", "environment": "..."}

Configure TABLE_NAME in the Lambda environment to point to the DynamoDB
bug-report table, whose partition key is ticketId.
"""

import logging
import os
import uuid
from datetime import datetime, timezone

import boto3

LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(logging.INFO)
REQUIRED_FIELDS = ("description", "stepsToReproduce", "environment")


def lambda_handler(event, context):
    """Validate bug details, save a ticket, and return its ID and status."""
    if not isinstance(event, dict):
        return {"error": "invalid_request", "message": "Expected a JSON object."}

    details = {}
    for field in REQUIRED_FIELDS:
        value = event.get(field)
        if not isinstance(value, str) or not value.strip():
            return {
                "error": "missing_or_invalid_field",
                "field": field,
                "message": f"Provide a non-empty {field} string.",
            }
        details[field] = value.strip()

    table_name = os.environ.get("TABLE_NAME")
    if not table_name:
        LOGGER.error("TABLE_NAME environment variable is not configured")
        return {"error": "service_unavailable", "message": "Ticket storage is not configured."}

    ticket_id = str(uuid.uuid4())
    item = {
        "ticketId": ticket_id,
        **details,
        "status": "OPEN",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }

    try:
        boto3.resource("dynamodb").Table(table_name).put_item(Item=item)
    except Exception:
        LOGGER.exception("Unable to save bug report ticket %s", ticket_id)
        return {"error": "storage_failed", "message": "Unable to create a ticket right now."}

    LOGGER.info("Created bug report ticket %s", ticket_id)
    return {"ticketId": ticket_id, "status": "OPEN"}
