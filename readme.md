Aimen Saeed - BSCS22079

# Building Resilient Distributed Systems (PDC Assignment)

This project demonstrates fault tolerance in a distributed system using FastAPI and the Circuit Breaker pattern.

The goal of this implementation is to prevent the backend application from becoming unresponsive when an external AI/LLM service becomes unavailable or times out.

---

# Problem Implemented

## Fault Tolerance (Problem 3)

The original architecture waits synchronously for an external LLM API response. If the external API crashes or becomes slow, the backend blocks incoming requests and reduces application responsiveness.

To solve this problem, this project implements:

- Circuit Breaker Pattern
- Timeout Handling
- Fallback Responses
- FastAPI Middleware Header

---

# Technologies Used

- Python
- FastAPI
- Uvicorn
- HTTPX
- PyBreaker
- Pytest
- VS Code

---

# Project Structure

```text
PDC-Sp24-BSCS22079-Saeed/
│
├── main.py
├── test_failure.py
├── requirements.txt
├── README.md
└── venv/
```

---

# How To Run The Project

## Step 1: Open Project in VS Code

Open the project folder inside Visual Studio Code.

---

## Step 2: Create Virtual Environment

Open terminal in VS Code and run:

python -m venv venv

---

## Step 3: Activate Virtual Environment

For Windows PowerShell:

.\venv\Scripts\activate

---

## Step 4: Install Required Packages

pip install -r requirements.txt


If requirements.txt does not work:

pip install fastapi uvicorn httpx pybreaker pytest


---

## Step 5: Run FastAPI Server

uvicorn main:app --host 127.0.0.1 --port 8001


---

## Step 6: Open API Documentation

Open browser and visit:

http://127.0.0.1:8001/docs

---

# Testing the Circuit Breaker

Inside Swagger Docs:

1. Open POST `/ask-ai`
2. Click "Try it out"
3. Enter any prompt
4. Execute request

Since the external LLM API is intentionally unavailable, the backend returns a fallback response instead of hanging.

Example response:

```json
{
  "status": "fallback",
  "message": "External LLM failed, but the app is still responsive."
}
```

This demonstrates successful fault tolerance handling.

---

# Running Tests

To run automated tests:

pytest


---

# Required Middleware Header

Every API response includes:

```http
X-Student-ID: BSCS22079
```

This middleware was implemented according to assignment requirements.

---

# GitHub Repository Naming

Repository naming format:

```text
PDC-Sp24-BSCS22079-Saeed
```

---

# Conclusion

This project demonstrates how resilience patterns such as circuit breakers can improve reliability and responsiveness in distributed systems when external services fail.