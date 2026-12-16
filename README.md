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

- Add Amazon Bedrock Guardrails
- Implement Retrieval-Augmented
