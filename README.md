
# OpsFlo AI Assignment

## Project Overview

This project contains two AI-based tasks developed as part of the OpsFlo AI assignment.

The project uses Python, Ollama (Qwen2.5:3B), SQLite, and Pydantic to demonstrate AI-powered maintenance complaint classification and structured tool calling.

## Tasks Implemented

### Task 1: Intelligent Maintenance Agent

An AI-powered maintenance agent that analyzes equipment complaints and generates a structured maintenance report.

**Features:**
- Accepts equipment complaints from users.
- Classifies complaints into Mechanical, Electrical, Sensor, or Other.
- Assigns priority levels: High, Medium, or Low.
- Generates practical maintenance recommendations.
- Uses Ollama with the Qwen2.5:3B model.
- Stores complaint details in an SQLite database.

**Technologies:**
- Python
- Ollama
- Qwen2.5:3B
- SQLite
- JSON

### Task 5: Structured Tool Calling and Function Execution

An AI-based tool-calling application that identifies the appropriate function based on user requests and executes it.

**Available Tools:**
1. `get_equipment_status` – Checks equipment status.
2. `create_maintenance_ticket` – Creates and stores maintenance tickets.
3. `check_spare_parts` – Checks spare part availability.

**Features:**
- Uses Ollama function/tool calling.
- Validates input using Pydantic models.
- Executes Python functions based on AI tool selection.
- Stores maintenance tickets in SQLite.
- Handles invalid inputs and validation errors.

**Technologies:**
- Python
- Ollama
- Qwen2.5:3B
- Pydantic
- SQLite

## Project Structure

```text
opsflo-ai-assignment/
│
├── task1_maintenance_agent/
│   ├── main.py
│   └── view_db.py
│
├── task5_tool_calling/
│   ├── main.py
│   ├── ai_tools.py
│   ├── tools.py
│   └── models.py
│
├── main.py
├── test_ai.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Prerequisites

- Python 3.9 or above
- Ollama installed
- Qwen2.5:3B model downloaded

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kavyasri35/opsflo-ai-assignment.git
```

### 2. Navigate to the Project Folder

```bash
cd opsflo-ai-assignment
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the Ollama Model

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama application/service is running before executing the project.

## Running the Project

Run the main application from the project root:

```bash
python main.py
```

Follow the menu instructions to select and execute the required task.

## Testing

The following scenarios were tested:

### Task 1
- Mechanical complaint classification.
- Electrical complaint classification.
- Sensor complaint classification.
- Priority assignment and maintenance recommendations.
- Complaint storage in SQLite.

### Task 5
- Equipment status checking.
- Maintenance ticket creation.
- Spare part availability checking.
- Valid and invalid equipment IDs.
- Input validation using Pydantic.

## Database

SQLite databases are created locally when the applications execute.

- Task 1: `maintenance.db`
- Task 5: `maintenance_tickets.db`

## Conclusion

This project demonstrates AI-powered maintenance complaint classification, structured tool calling, Python function execution, input validation, and SQLite database integration using a locally running Large Language Model.

## GitHub Repository

https://github.com/Kavyasri35/opsflo-ai-assignment
