# 🤖 AI Customer Support Chatbot with Amazon Bedrock AgentCore

### Intelligent Customer Support | AWS Generative AI Portfolio

![AWS](https://img.shields.io/badge/AWS-Amazon_Bedrock-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Generative AI](https://img.shields.io/badge/Generative_AI-AgentCore-green)
![MIT Licence](https://img.shields.io/badge/License-MIT-yellow)

## 📌 Project Overview

This project demonstrates the development of an AI-powered customer support chatbot using Amazon Bedrock AgentCore, AWS Lambda, Amazon DynamoDB and Amazon Bedrock Evaluations.

The solution automates customer enquiries, collects technical bug reports, provides FAQ-grounded responses and redirects unsupported requests to human customer support.

The project showcases practical experience in:

- Generative AI application development
- Prompt engineering
- Intelligent request routing
- Stateful conversational AI
- AWS serverless architecture
- AI agent tool integration
- Automated AI evaluation

---

## 🎯 Business Problem

E-commerce businesses receive numerous customer enquiries about orders, payments, shipping, returns and technical problems.

Manually processing these requests can lead to:

- Slow response times
- Inconsistent customer experiences
- Increased support workload
- Delayed technical issue reporting
- Difficulty tracking customer-reported bugs

### Proposed Solution

An AI-powered customer support assistant that automatically identifies customer intent and selects the appropriate workflow.

The chatbot supports three primary request categories:

1. **Bug Reports:** Collect technical details and create support tickets.
2. **Platform Questions:** Answer customer enquiries using an embedded FAQ.
3. **Other Requests:** Redirect unsupported enquiries to human support.

---

## 🏗️ System Architecture

The solution uses Amazon Bedrock AgentCore Managed Harness to manage conversations and execute the chatbot's system instructions.

### Architecture Flow

**Customer Request**

↓

**Amazon Bedrock AgentCore Managed Harness**

↓

**AI-Powered Request Classification**

↓

**Selected Customer Support Workflow**

### Workflow 1: Bug Reporting

Customer Request

→ Multi-turn Information Collection

→ Amazon Bedrock AgentCore Gateway

→ AWS Lambda

→ Amazon DynamoDB

→ Ticket Confirmation

### Workflow 2: FAQ Support

Customer Question

→ Intent Identification

→ Embedded FAQ Knowledge

→ Grounded Customer Response

### Workflow 3: Human Escalation

Unsupported Customer Request

→ Request Classification

→ Human Support Referral

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Amazon Bedrock AgentCore | Managed AI agent execution |
| Amazon Nova Pro | Foundation model |
| AgentCore Gateway | AI agent tool integration |
| AWS Lambda | Serverless bug-report processing |
| Amazon DynamoDB | Bug-report ticket storage |
| Amazon Bedrock Evaluations | Automated response evaluation |
| AWS CloudFormation | Infrastructure provisioning |
| Python | Application and automation scripts |
| JSON | Test cases and evaluation datasets |
| GitHub | Source code and portfolio documentation |

---

## 🚀 Key Features

### 1. Intelligent Request Routing

The chatbot uses a structured system prompt to classify customer messages into three mutually exclusive categories.

This enables the assistant to select the appropriate workflow without requiring a separate classification service.

### 2. Automated Bug Reporting

The chatbot collects three essential pieces of information:

- Bug description
- Steps to reproduce the problem
- Customer environment, including browser, operating system or device

The assistant asks follow-up questions when information is missing.

Once all required details are collected, it invokes:

`bugreports___create_bug_report`

The tool creates a support ticket through AWS Lambda and stores the information in Amazon DynamoDB.

### 3. FAQ-Grounded Customer Support

The chatbot answers supported customer questions about:

- Orders
- Shipping
- Returns
- Payments

Responses are grounded in the provided FAQ documentation.

If the FAQ does not contain sufficient information, the chatbot redirects the customer to human support instead of inventing an answer.

### 4. Human Support Escalation

Requests outside the chatbot's supported categories are politely redirected to a human support representative.

### 5. Stateful Conversations

The AgentCore Managed Harness maintains conversation context across multiple messages.

This allows customers to provide technical information gradually during bug-report collection.

---

## 📸 Project Demonstration

### 1. Automated Bug Reporting

The chatbot collects technical details through conversation and invokes the bug-report tool after receiving all required information.

![Bug Report Transcript](./bug-report-transcript.png)

### 2. DynamoDB Ticket Storage

Successful bug reports are stored in Amazon DynamoDB for tracking and follow-up.

![DynamoDB Evidence](./DynamoB_Evidence_screenshot.png)

### 3. FAQ-Grounded Customer Support

The chatbot responds to supported questions using the embedded FAQ documentation.

![FAQ Customer Support](./covered_question_response.png)

### 4. Unsupported FAQ Question

When information is unavailable in the FAQ, the chatbot redirects the customer to human support.

![Unsupported FAQ Question](./uncovered_question_response.png)

### 5. Out-of-Scope Request

Requests outside the supported categories receive a polite human-support referral.

![Human Support Escalation](./other_request_response.png)

### 6. Amazon Bedrock Evaluation Results

The chatbot achieved an average correctness score of 0.88 across four evaluation scenarios.

![Bedrock Evaluation Results](./bedrock_eval_results.png)

---

## 📊 Testing and Evaluation

The solution was tested using Amazon Bedrock Evaluations with an LLM-as-a-judge approach.

### Evaluation Summary

| Metric | Result |
|--------|--------|
| Evaluation Job | bug-report-eval-run-2 |
| Test Cases | 4 |
| Average Correctness | 0.88 |
| Evaluation Model | Amazon Nova Pro |
| Evaluation Method | LLM-as-a-Judge |

### Test Scenarios

The evaluation covered:

1. Bug-report handling
2. FAQ-covered customer questions
3. FAQ-uncovered customer questions
4. Out-of-scope requests

### Evaluation Files

The repository includes:

- `harness-tests.json`
- `flow-tests.json`
- `output_eval_dataset.jsonl`
- `evaluation-observations.txt`

These files document the test scenarios, generated responses and evaluation findings.

### Key Evaluation Insight

The evaluation process demonstrated the importance of testing AI responses for correctness rather than relying solely on successful application execution.

---

## 💻 Technical Skills Demonstrated

### Generative AI

- Prompt engineering
- AI agent orchestration
- Conversational AI
- Intent classification
- Multi-turn information gathering
- Grounded response generation

### AWS Cloud Engineering

- Amazon Bedrock AgentCore
- AgentCore Gateway
- AWS Lambda
- Amazon DynamoDB
- AWS CloudFormation
- Amazon Bedrock Evaluations

### Software Engineering

- Python
- JSON
- API and tool integration
- Automated testing
- Error handling
- Git and GitHub
- Technical documentation

---

## 🧠 Challenges and Lessons Learned

### Challenge 1: Reliable Request Classification

One of the main challenges was designing a system prompt that consistently distinguished technical bug reports from general customer questions.

**Solution:**

I implemented explicit routing instructions defining the three supported request categories.

### Challenge 2: Multi-Turn Bug Reporting

Customers do not always provide complete technical information in their first message.

**Solution:**

I designed the chatbot to collect missing information through follow-up questions before invoking the bug-report tool.

### Challenge 3: AI Response Evaluation

Successful execution does not automatically guarantee a correct or useful response.

**Solution:**

I developed test scenarios covering the supported request categories and evaluated the generated responses using Amazon Bedrock Evaluations.

The evaluation achieved an average correctness score of 0.88 across four test cases.

---

## 🔐 Security and Production Considerations

The project demonstrates a working AI support prototype.

For production deployment, additional considerations include:

- Least-privilege IAM permissions
- Secure management of AWS credentials
- Customer information protection
- Input validation
- Monitoring and logging
- Prompt injection resistance
- Error handling
- Cost monitoring

AWS credentials and private configuration files should never be committed to public repositories.

---

## 🔮 Future Improvements

Potential enhancements include:

- Integrating Amazon Bedrock Guardrails
- Implementing Retrieval-Augmented Generation using Amazon Bedrock Knowledge Bases
- Building a web-based customer support interface
- Adding CloudWatch monitoring dashboards
- Expanding automated evaluation scenarios
- Improving prompt injection resistance
- Introducing customer authentication
- Supporting additional customer service workflows

---

## 📁 Repository Contents

The repository contains:

- `README.md` — Project documentation
- `system_prompt.txt` — AI chatbot system instructions
- `online_shop_faq.md` — FAQ knowledge document
- `harness-tests.json` — AgentCore test scenarios
- `flow-tests.json` — Additional routing test scenarios
- `output_eval_dataset.jsonl` — Evaluation dataset
- `evaluation-observations.txt` — Evaluation findings
- Project screenshots — Implementation and testing evidence

---

## 🏆 Project Outcomes

This project demonstrates an end-to-end AI customer support prototype built with AWS generative AI and serverless technologies.

### Key Achievements

✅ Implemented intelligent customer request routing

✅ Developed multi-turn bug-report collection

✅ Integrated AgentCore Gateway with AWS Lambda

✅ Stored support tickets in Amazon DynamoDB

✅ Implemented FAQ-grounded responses

✅ Added human support escalation

✅ Developed automated evaluation scenarios

✅ Achieved an average correctness score of 0.88

---

## 👨‍💻 Author

**Jameeli2**

AWS AI and Machine Learning Practitioner

**GitHub:** https://github.com/Jameeli2

---

## 📚 Acknowledgements

Developed as part of the AWS AI and Machine Learning learning programme.

The project provided hands-on experience with Amazon Bedrock AgentCore, serverless architectures, prompt engineering and automated evaluation of generative AI applications.

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation evidence.