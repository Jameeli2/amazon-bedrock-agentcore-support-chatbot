# AI Customer Support Chatbot with Amazon Bedrock AgentCore

### Intelligent Customer Support | AWS Generative AI Portfolio

An AI-powered customer support chatbot built using Amazon Bedrock AgentCore, AWS Lambda, DynamoDB, and Amazon Bedrock Evaluations.

The solution automates customer enquiries, collects bug reports, provides FAQ-grounded answers, and escalates unsupported requests to human support.

## Project Overview

This project demonstrates how generative AI can automate customer support workflows using prompt engineering, stateful conversations, and AWS serverless services.

The chatbot identifies three categories of customer requests:

1. Bug reports
2. Platform and FAQ questions
3. Other requests requiring human assistance

## Architecture

The solution uses the following AWS services:

- Amazon Bedrock AgentCore Managed Harness
- Amazon Bedrock AgentCore Gateway
- Amazon Nova Pro
- AWS Lambda
- Amazon DynamoDB
- Amazon Bedrock Evaluations
- AWS CloudFormation

### Bug Reporting Workflow

Customer Request
→ AgentCore Managed Harness
→ Multi-turn Information Collection
→ AgentCore Gateway
→ AWS Lambda
→ DynamoDB Ticket Storage
→ Ticket Confirmation

## Key Features

### 1. Intelligent Request Routing

Uses a structured system prompt to classify incoming customer messages and select the appropriate support workflow.

### 2. Automated Bug Reporting

Collects:

- Bug description
- Steps to reproduce
- Device, operating system or browser information

Once all information is available, the chatbot invokes the `bugreports___create_bug_report` tool.

### 3. FAQ-Grounded Responses

Answers customer questions about:

- Orders
- Shipping
- Returns
- Payments

Responses are grounded in the provided FAQ documentation.

### 4. Human Support Escalation

Requests outside the chatbot's supported scope are politely redirected to human customer support.

### 5. Stateful Conversations

Maintains conversation context across multiple messages, allowing customers to provide bug-report details gradually.

## Testing and Evaluation

The solution was tested using Amazon Bedrock Evaluations with an LLM-as-a-judge approach.

**Evaluation results:**

- Evaluation job: `bug-report-eval-run-2`
- Test cases: 4
- Average correctness score: 0.88
- Evaluation model: Amazon Nova Pro

The evaluation assessed response quality across different customer-support scenarios.

## Technical Skills Demonstrated

- Generative AI application development
- Prompt engineering
- AWS serverless architecture
- AgentCore Gateway integration
- AWS Lambda development
- DynamoDB integration
- Conversational AI
- Automated LLM evaluation
- AWS CloudFormation
- AI workflow orchestration

## Challenges and Lessons Learned

One major challenge was designing a system prompt that reliably distinguished bug reports from general customer questions.

The solution required clear routing instructions and structured information collection before invoking backend tools.

Testing also highlighted the importance of evaluating AI responses rather than assuming that successful execution guarantees correct behaviour.

 ## Future Improvements

- Integrate Amazon Bedrock Guardrails for additional AI safety.
- Implement Retrieval-Augmented Generation (RAG) using Amazon Bedrock Knowledge Bases.
- Build a web-based customer support interface.
- Add CloudWatch monitoring and operational dashboards.
- Expand automated evaluations to include more edge cases and prompt injection tests.

## Project Results

This project demonstrates an end-to-end AWS Generative AI customer support solution.

Key achievements:

- Implemented three customer request routing paths.
- Developed multi-turn bug-report collection.
- Integrated Amazon Bedrock AgentCore Gateway with AWS Lambda.
- Persisted customer bug reports in Amazon DynamoDB.
- Evaluated chatbot responses using Amazon Bedrock Evaluations.
- Achieved an average correctness score of 0.88 across four evaluation cases.
## Project Demonstration

### Automated Bug Reporting

The chatbot collects bug details through conversation,
creates a support ticket using AWS Lambda,
and stores the ticket in Amazon DynamoDB.

bug-report-transcript.png

### DynamoDB Ticket Storage

DynamoB_Evidence_screenshot.png

### FAQ-Grounded Customer Support

covered_question_response.png

### Human Support Escalation

uncovered_question_response.png

other_request_response.png

### Amazon Bedrock Evaluation Results

The chatbot achieved an average correctness score of
0.88 across four evaluation scenarios.

bedrock_eval_results.png


## Author

**Jameeli2**

GitHub: https://github.com/Jameeli2

## Acknowledgements

Developed as part of the AWS AI and Machine Learning learning programme, using Amazon Bedrock AgentCore and related AWS services.

