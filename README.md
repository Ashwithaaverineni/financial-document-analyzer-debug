#Project Overview

The Financial Document Analyzer is a backend application built using FastAPI that processes financial text or documents and generates structured insights using AI.

The system demonstrates clean backend architecture, secure API key management, database integration using SQLAlchemy, and RESTful API design.

#Project Status

Fixed and working code
Secure environment variable management
Database integration implemented
GitHub push protection issue resolved
Modular project structure

#Bugs Found and How They Were Fixed

Hardcoded API Key

Problem
The OpenAI API key was initially hardcoded inside project files, causing security risks and GitHub push protection errors.

Fix
Removed hardcoded key
Implemented .env based configuration
Accessed key using os.getenv(“OPENAI_API_KEY”)
Added .env to .gitignore
Regenerated compromised key

Result
Secure and production ready configuration.



#GitHub Push Protection Error

Problem
Push was rejected due to secret scanning detecting exposed API key.

Fix
Removed .env from Git tracking
Reinitialized Git repository
Uploaded clean version without secrets

Result
Clean repository with no sensitive data.


#Database Session Handling

Problem
Improper session handling risked connection leaks.

Fix
Implemented proper SQLAlchemy session lifecycle
Closed database sessions after queries

Result
Stable and reliable database interaction.

#Tech Stack

Python
FastAPI
SQLAlchemy
SQLite
OpenAI API
Uvicorn

#Project Structure

main.py – FastAPI application and routes
database.py – Database configuration
models.py – SQLAlchemy models
agents.py – AI interaction logic
tools.py – Utility functions
task.py – Business logic
requirements.txt – Dependencies

#Database Integration

The system uses SQLite with SQLAlchemy ORM.

#Data stored includes:
Analysis ID
AI generated summary
Timestamp
Processed content

The database is automatically created when the application starts

#API Documentation

After running the server, interactive API documentation is available at:

http://127.0.0.1:8000/docs

POST /analyze

Analyzes financial content and stores result in database.

Example Request

{
“content”: “Financial report text here”
}

#Example Response

{
“analysis_id”: 1,
“summary”: “AI generated financial insights”
}



#GET /results

Returns all stored analysis results.

Example Response

[
{
“id”: 1,
“summary”: “Generated insight”,
“created_at”: “timestamp”
}
]

#Bonus Implementation

Database Integration
The project stores AI analysis results persistently using SQLAlchemy ORM and SQLite.

Queue Worker Model Upgrade Plan
To handle concurrent requests and heavy workloads, the system can be upgraded using Redis and Celery.

#Proposed scalable flow:

API receives request
Task pushed to Redis queue
Celery worker processes AI analysis asynchronously
Result stored in database
User retrieves result via API

#Benefits:

Non blocking request handling
Improved scalability
Better concurrency management

#Security Practices

No hardcoded credentials
Environment variable based API key management
.env excluded via .gitignore
Clean commit history

#Future Improvements

Authentication and user management
Async processing with Celery
Cloud deployment
Frontend dashboard
Multi document support
}
]
