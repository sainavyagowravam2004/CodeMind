\# CodeMind – AI-Powered Software Engineering Intelligence Platform



CodeMind is a full-stack software engineering platform designed to assist developers with code analysis, GitHub repository analysis, resume skill extraction, and interview preparation.



The platform combines Python-based backend services with a React frontend to provide developers with useful software development and career preparation tools.



\## Features



\### 1. Python Code Analysis

\- Analyze Python source code.

\- Identify code issues and potential improvements.

\- Display static analysis results.



\### 2. GitHub Repository Analysis

\- Analyze public GitHub repositories.

\- Identify Python files in repositories.

\- Perform static analysis on repository files.



\### 3. AI Code Review

\- Provides an AI-powered code review integration using Google Gemini.

\- Designed to generate code feedback and improvement suggestions.

\- Requires a valid Gemini API key and available API quota.



\### 4. Resume Management

\- Upload PDF resumes.

\- Extract resume text.

\- Identify skills from extracted resume content.



\### 5. Interview Preparation

\- Generate interview questions based on selected technical topics and difficulty levels.

\- Evaluate submitted answers and provide feedback.



Note: The current interview question generation and answer evaluation use local rule-based logic.



\### 6. User Authentication

\- User registration and login.

\- Password hashing and verification.

\- User-specific application data.



\### 7. Project and Repository Management

\- Create and manage project records.

\- Register GitHub repository details.



\## Technology Stack



| Layer | Technologies |

|---|---|

| Frontend | React.js, Vite, JavaScript, CSS |

| Backend | Python, FastAPI |

| Database | PostgreSQL |

| ORM | SQLAlchemy |

| Authentication | Password hashing and verification |

| Code Analysis | Python static analysis |

| AI Integration | Google Gemini API |

| Version Control | Git and GitHub |



\## System Architecture



```text

&#x20;                CodeMind Platform

&#x20;                       |

&#x20;             React Frontend (Vite)

&#x20;                       |

&#x20;                FastAPI Backend

&#x20;                       |

&#x20;      --------------------------------

&#x20;      |              |               |

&#x20; Code Analysis   Resume Services  Interview Services

&#x20;      |              |               |

&#x20; GitHub Analysis  Skill Extraction  Evaluation

&#x20;      |

&#x20; Google Gemini Integration

&#x20;      |

&#x20;      PostgreSQL Database

```



\## Project Structure



```text

CodeMind/

│

├── backend/

│   ├── models/

│   ├── services/

│   ├── main.py

│   ├── auth.py

│   ├── database.py

│   ├── analysis\_routes.py

│   ├── github\_routes.py

│   ├── interview\_routes.py

│   ├── resume\_routes.py

│   ├── project\_routes.py

│   ├── repository\_routes.py

│   └── requirements.txt

│

├── frontend/

│   ├── public/

│   ├── src/

│   ├── package.json

│   └── vite.config.js

│

├── .gitignore

└── README.md

```



\## Installation and Setup



\### Prerequisites



\- Python 3.10 or later

\- Node.js and npm

\- PostgreSQL

\- Git



\### 1. Clone the Repository



```bash

git clone https://github.com/sainavyagowravam2004/CodeMind.git

cd CodeMind

```



\### 2. Set Up the Backend



Create and activate a virtual environment:



```bash

python -m venv .venv

```



Windows CMD:



```cmd

.venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r backend/requirements.txt

```



\### 3. Configure Environment Variables



Create a `.env` file in the project root.



Add your own PostgreSQL connection string and Gemini API key:



```env

DATABASE\_URL=postgresql://YOUR\_USERNAME:YOUR\_PASSWORD@localhost:5432/YOUR\_DATABASE

GEMINI\_API\_KEY=YOUR\_GEMINI\_API\_KEY

```



Never upload your actual `.env` file or API credentials to GitHub.



Create the PostgreSQL database before starting the backend.



\### 4. Start the Backend



From the project root:



```bash

python -m uvicorn backend.main:app --port 8001

```



Backend URL:



http://127.0.0.1:8001



Interactive API documentation:



http://127.0.0.1:8001/docs



\### 5. Start the Frontend



Open another terminal:



```bash

cd frontend

npm install

npm run dev

```



Frontend URL:



http://localhost:5173



\## API Documentation



FastAPI provides interactive API documentation through Swagger UI.



http://127.0.0.1:8001/docs



\## Current Project Status



The following features have been tested locally:



\- User registration and login

\- Python static code analysis

\- GitHub repository analysis

\- Project and repository creation

\- Interview question generation

\- Interview answer evaluation

\- Resume PDF upload and text extraction

\- Resume skill extraction



AI-powered Gemini review depends on API availability and quota and has not yet been fully verified.



\## Future Enhancements



\- Improve AI-powered code review.

\- Add more programming languages for static analysis.

\- Enhance repository-level code quality reporting.

\- Improve interview answer evaluation with semantic AI feedback.

\- Add more resume analysis and job matching capabilities.

\- Deploy the application to a cloud platform.



\## Author



\*\*Gowravam Sai Navya\*\*



B.Tech – Computer Science and Engineering (Cyber Security)



GitHub: https://github.com/sainavyagowravam2004



\---



If you find this project useful, feel free to explore the repository and its features.





\## Application Screenshots



\### 1. Dashboard

!\[CodeMind Dashboard](docs/screenshots/dashboard.png)



\### 2. Python Code Analysis

!\[Python Code Analysis](docs/screenshots/python-analysis.png)



\### 3. GitHub Repository Analysis

!\[GitHub Repository Analysis](docs/screenshots/github-analysis.png)



\### 4. Interview Preparation

!\[Interview Preparation](docs/screenshots/interview-preparation.png)



