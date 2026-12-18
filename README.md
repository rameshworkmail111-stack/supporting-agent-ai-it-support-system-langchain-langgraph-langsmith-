# Supporting Agent – AI-Powered IT Employee Support System

An AI-powered IT support platform that helps employees troubleshoot technical issues, retrieve answers from IT knowledge documents, and create support tickets when issues remain unresolved.

## 1. Project Overview

Supporting Agent is an employee-facing AI IT helpdesk application designed to streamline internal IT support.

It combines Retrieval-Augmented Generation (RAG), issue classification, knowledge retrieval, and ticket management to provide guided troubleshooting assistance.

The system also identifies potential security incidents and directs employees to the appropriate human security support channel.

## 2. Key Features

- **AI-Powered IT Support:** Conversational interface for employee IT queries.
- **Issue Classification:** Categorizes technical issues and assigns priority levels.
- **Knowledge-Based Responses:** Retrieves relevant information from IT documentation using RAG.
- **Source References:** Returns supporting document information with generated answers.
- **Ticket Management:** Create, view, and update IT support tickets.
- **Security Escalation:** Identifies potential security incidents and triggers escalation guidance.
- **Employee Dashboard:** Provides access to AI Support Chat, My Tickets, and Support History.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Backend Framework | FastAPI |
| Frontend | React 18 |
| Frontend Integration | Babel Standalone, CDN |
| LLM | Google Gemini |
| Embeddings | Gemini Embedding Model |
| RAG Framework | LangChain |
| Text Processing | RecursiveCharacterTextSplitter |
| Vector Storage | NumPy-based local vector store |
| Data Storage | JSON |
| API Validation | Pydantic |
| API Documentation | Swagger / OpenAPI |
| Version Control | Git and GitHub |

**Note:** Workflow orchestration currently uses native Python. LangGraph, PostgreSQL, SQLAlchemy, and ChromaDB are not part of the active implementation.

## 4. System Architecture

```text
                 Employee
                    |
                    v
            React Employee UI
                    |
                    v
              FastAPI Backend
                    |
                    v
           Support Agent Workflow
                    |
          +---------+---------+
          |         |         |
          v         v         v
       Issue     Security   Knowledge
    Classification Escalation Retrieval
          |         |         |
          |         |         v
          |         |    NumPy Vector Store
          |         |         |
          |         |         v
          |         |    Gemini LLM
          |         |         |
          +---------+---------+
                    |
                    v
            Support Response
                    |
          +---------+---------+
          |                   |
          v                   v
     Employee Reply       Ticket Management
                              |
                              v
                         JSON Storage
```

## 5. Project Structure

```text
Supporting-Agent/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── chat.py
│   │       ├── tickets.py
│   │       ├── employees.py
│   │       ├── devices.py
│   │       ├── auth.py
│   │       └── escalations.py
│   │
│   ├── core/
│   ├── database/
│   ├── graph/
│   ├── knowledge_base/
│   ├── rag/
│   └── main.py
│
├── data/
│   └── Local application data
│
├── frontend/
│   ├── index.html
│   ├── app.jsx
│   └── styles.css
│
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Setup and Installation

### Prerequisites

- Python 3.13
- Git
- Google Gemini API credentials
- Modern web browser

### Step 1: Clone the repository

```powershell
git clone https://github.com/rameshworkmail111-stack/supporting-agent-ai-it-support-system-langchain-langgraph-langsmith-.git

cd supporting-agent-ai-it-support-system-langchain-langgraph-langsmith-
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file using `.env.example` as the template.

Configure the required Gemini API credentials and other application settings.

Never commit API keys or secrets to GitHub.

### Step 5: Run the application

Execute from the project root:

```powershell
python -m uvicorn app.main:app --reload
```

## 7. Application Access

| Resource | URL |
|---|---|
| Employee Support Portal | http://127.0.0.1:8000/ |
| FastAPI Swagger Documentation | http://127.0.0.1:8000/docs |
| API Health Check | http://127.0.0.1:8000/health |

## 8. API Capabilities

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/chat/` | Submit an IT support query |
| POST | `/api/v1/tickets/` | Create a support ticket |
| GET | `/api/v1/tickets/` | Retrieve employee tickets |
| GET | `/api/v1/tickets/{ticket_id}` | Retrieve an individual ticket |
| PATCH | `/api/v1/tickets/{ticket_id}` | Update ticket information |

Additional API routes are registered for employee, device, authentication, and escalation functionality.

## 9. Testing

The project includes test scripts for:

- Document loading
- Text cleaning
- Text chunking
- Embedding generation
- Vector storage
- Document retrieval
- RAG pipeline evaluation

Example:

```powershell
python -m pytest
```

## 10. Current Implementation Scope and Limitations

This is a working MVP developed for demonstration and further development.

- Application data is currently stored using JSON rather than a production database.
- The frontend uses a fixed demonstration employee identity (`EMP001`); full authentication is not implemented.
- The current knowledge base contains a synthetic Wi-Fi troubleshooting document.
- Issue classification is keyword-based rather than a trained machine learning classifier.
- Workflow orchestration currently uses native Python rather than the LangGraph runtime.
- Support History is maintained within the active browser session.
- The React frontend uses CDN and Babel Standalone rather than a production build pipeline.

## 11. Future Enhancements

- Integrate PostgreSQL for persistent application storage.
- Implement secure employee authentication and role-based access control.
- Expand the IT knowledge base with approved organizational documents.
- Implement a complete IT engineer dashboard.
- Add administrative knowledge document management.
- Introduce persistent conversation history.
- Improve issue classification and workflow orchestration.
- Add comprehensive monitoring, evaluation, and deployment infrastructure.

## 12. Project Goal

The goal of Supporting Agent is to reduce repetitive IT helpdesk workload, improve employee support experiences, and enable faster, knowledge-driven resolution of technical issues.

---

**Project:** Supporting Agent – AI-Powered IT Employee Support System  
**Repository:** [GitHub Repository](https://github.com/rameshworkmail111-stack/supporting-agent-ai-it-support-system-langchain-langgraph-langsmith-)

--- 

## Application Screenshots

### Employee Dashboard
![Employee Dashboard](screenshots/dashboard_1.png)

### AI Support Chat
![AI Support Chat](screenshots/dashboard_2.png)

### Ticket Management
![Ticket Management](screenshots/tickets.png)