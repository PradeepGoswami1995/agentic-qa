# Agentic QA

**An AI-powered Agentic QA Automation Framework built with Python, Playwright, and Google Gemini.**

## Overview

Agentic QA is a demo framework designed to explore how AI agents can assist in software testing.

The framework uses Google Gemini to understand software requirements and generate test scenarios. It then uses Playwright to execute browser-based tests and generates an HTML execution report.

The Toast Repair application is currently used as the demo application.

## Key Features

- AI-powered requirement analysis
- Dynamic test scenario generation using Google Gemini
- Browser automation using Playwright
- Automated test execution
- HTML execution reports
- Python-based modular architecture

## Tech Stack

- **Language:** Python
- **Browser Automation:** Playwright
- **AI Model:** Google Gemini
- **AI SDK:** Google GenAI
- **Reporting:** HTML
- **Version Control:** Git and GitHub

## Project Workflow

1. Understand software requirements.
2. Analyze requirements using Google Gemini.
3. Generate test scenarios.
4. Execute scenarios using Playwright.
5. Validate application behavior.
6. Generate an HTML execution report.

## Project Structure

```text
AI QA Agent/
│
├── base_agent.py
├── main.py
├── order_automation.py
├── report_generator.py
├── report_template.html
├── scenarios.py
├── test_agent.py
├── test_gemini.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/PradeepGoswami1995/agentic-qa.git
cd agentic-qa
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright browser

```bash
playwright install chromium
```

### 6. Configure Gemini API Key

Set your Gemini API key as an environment variable.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY = "YOUR_API_KEY"
```

Never commit your API key to GitHub.

### 7. Run the project

```bash
python main.py
```

## Future Improvements

- Dynamic test execution based on AI-generated scenarios
- Intelligent test result analysis
- Improved agent decision-making
- Integration with CI/CD pipelines
- Cloud-based test execution

## Disclaimer

This is a learning and demonstration project exploring AI-powered software testing and agentic automation. Toast Repair is used as a demo application.