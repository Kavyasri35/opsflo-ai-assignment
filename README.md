
# OpsFlo AI – Intelligent Maintenance System

## Project Overview

OpsFlo AI is an AI-powered industrial maintenance system developed using Python, Ollama, SQLite, and Pydantic.

The project contains two main modules:

1. Intelligent Maintenance Agent
2. Structured Tool Calling and Function Execution

The system helps analyze equipment complaints, identify maintenance priorities, generate recommendations, check equipment status, create maintenance tickets, and verify spare parts availability.

## Technologies Used

- Python 3
- Ollama
- Qwen 2.5 (3B)
- SQLite
- Pydantic
- JSON

## Task 1: Intelligent Maintenance Agent

### Description

The Intelligent Maintenance Agent uses a locally running AI model to analyze equipment complaints.

### Features

- AI-based complaint classification
- Equipment category identification
- Maintenance priority classification
- AI-generated maintenance recommendations
- SQLite database integration
- Saving and retrieving maintenance complaints

### Categories

- Mechanical
- Electrical
- Sensor
- Other

### Priority Levels

- High
- Medium
- Low

### Execution

```bash
python main.py
```

Select option 1 to run the Intelligent Maintenance Agent.

## Task 5: Structured Tool Calling and Function Execution

### Description

This module uses the Qwen 2.5 model to understand user requests, select the appropriate function, generate arguments, and execute the selected Python tool.

### Available Tools

**1. Get Equipment Status**

Retrieves equipment information and current status.

Sample equipment:

- EQ101 – Motor
- EQ102 – Temperature Sensor

**2. Create Maintenance Ticket**

Creates maintenance tickets and stores ticket information in SQLite.

**3. Check Spare Parts**

Checks spare parts availability based on the requested quantity.

### Validation

Pydantic is used to validate input data, including:

- Required fields
- Minimum string length
- Valid priority values
- Positive spare part quantities

### Execution

```bash
python main.py
```

Select option 2 to run the AI Tool Calling System.

## Project Structure

```text
opsflo-ai-assignment/
│
├── task1_maintenance_agent/
│   ├── main.py
│   ├── view_db.py
│   └── maintenance.db
│
├── task5_tool_calling/
│   ├── main.py
│   ├── ai_tools.py
│   ├── tools.py
│   ├── models.py
│   └── maintenance_tickets.db
│
├── shared/
│
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project

```bash
cd opsflo-ai-assignment
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and Start Ollama

Install Ollama and download the model:

```bash
ollama pull qwen2.5:3b
```

Ensure Ollama is running before starting the application.

### 7. Run the Application

```bash
python main.py
```

Choose option 1 or 2 from the main menu.

## Testing

The following scenarios were tested:

### Task 1

- Motor vibration and unusual noise – Mechanical, High
- Incorrect temperature sensor readings – Sensor, Medium
- Damaged wire and unstable power supply – Electrical, High

### Task 5

- Equipment status retrieval
- Maintenance ticket creation
- Spare parts availability
- Insufficient spare parts stock
- Invalid equipment ID handling
- Pydantic input validation

## Database

SQLite is used to store:

- Equipment complaints
- Maintenance recommendations
- Maintenance tickets

## Conclusion

OpsFlo AI demonstrates local LLM integration, AI-based classification, structured function calling, Python tool execution, data validation, and SQLite database operations.
