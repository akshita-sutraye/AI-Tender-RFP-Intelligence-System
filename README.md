
# AI Tender and RFP Intelligence System

## Project Overview

The AI Tender and RFP Intelligence System is a Generative AI-powered application designed to simplify the analysis of tender documents and Requests for Proposals (RFPs).

The system extracts important information, evaluates company eligibility, identifies potential risks, verifies document requirements and generates Bid/No-Bid recommendations to support business decision-making.

## Live Application

[Click here to access the application](https://ai-tender-rfp-intelligence-system-6qfflgbixtvfssyiqzergp.streamlit.app/)

## Key Features

- Tender document upload (PDF, DOCX and TXT)
- Automatic text extraction
- AI-powered tender summarization
- Structured tender information extraction
- Company profile management through user inputs
- Company eligibility assessment
- Risk and penalty analysis
- Document checklist generation
- Bid/No-Bid recommendation
- Final intelligence report generation
- Report downloads in Markdown and JSON formats
- Interactive Streamlit dashboard

## Technologies Used

- Python
- Generative AI
- LangChain
- Groq API
- GPT-OSS 120B
- Pydantic
- Streamlit

## LangChain Components Used

- Document Loaders
- Prompt Templates
- Chat Prompt Templates
- Chat Models
- Output Parsers
- RunnableParallel
- RunnableSequence
- RunnablePassthrough
- RunnableLambda

## Project Workflow

1. Upload a tender or RFP document.
2. Extract text from the document.
3. Extract structured tender information.
4. Collect company profile details.
5. Generate tender summary.
6. Perform eligibility analysis.
7. Identify potential risks and penalties.
8. Generate a document checklist.
9. Generate a Bid/No-Bid recommendation.
10. Generate the final intelligence report.

## Project Structure

```text
AI-Tender-RFP-Intelligence-System/
│
├── app.py
├── backend.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Application Outputs

- Tender Summary
- Structured Tender Details
- Eligibility Analysis
- Risk Analysis
- Document Checklist
- Bid/No-Bid Recommendation
- Final Intelligence Report

## How to Use

1. Open the live Streamlit application.
2. Upload a tender document.
3. Enter the company profile details.
4. Click on Analyze Tender.
5. Explore the generated analysis results.
6. Download the final report.

## Business Applications

- Tender and RFP analysis
- Procurement decision support
- Company eligibility verification
- Contract risk assessment
- Document compliance verification
- Business development decision-making

## Deployment

The application is deployed using Streamlit Community Cloud.

API credentials are securely managed using Streamlit Secrets and are not included in the repository.

## Limitations

- AI-generated results require human verification.
- Incomplete documents may lead to insufficient information.
- Application performance depends on API availability and document quality.

## Future Enhancements

- OCR support for scanned documents
- Multiple tender comparison
- PDF report generation
- Multilingual document support
- Tender analysis history

## Author

**Akshita Sutraye**

[GitHub Profile](https://github.com/akshita-sutraye)

---

Developed as an end-to-end Generative AI project using LangChain and Streamlit.
