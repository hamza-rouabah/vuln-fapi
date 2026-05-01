# 🔓 Intentionally Vulnerable FastAPI Application

> ⚠️ **WARNING: This application is intentionally insecure. It is designed exclusively for demonstrating SonarQube capabilites.**

---

## Overview

This is a deliberately vulnerable REST API built with [FastAPI](https://fastapi.tiangolo.com/). It simulates a basic user and item management system with authentication, and contains intentional security flaws across multiple modules.

It was created as a scan target for **SonarQube**, providing a realistic and meaningful set of findings for analysis and reporting.

---

## Project Structure

```
vuln-fapi/
├── main.py                  # App entry point, middleware configuration
├── auth.py                  # Password hashing, token creation and verification
├── database.py              # SQLite connection management, query execution
├── models.py                # Pydantic data models
├── routes/
│   ├── users.py             # User registration, login, listing endpoints
│   └── items.py             # Item CRUD endpoints
└── sonar-project.properties # SonarQube scanner configuration
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- [`uv`](https://github.com/astral-sh/uv) package manager
- Docker Desktop (for running SonarQube)

### Installation

```bash
uv init
uv add fastapi uvicorn
```

### Running the App

```bash
uv run uvicorn main:app --reload
```

The API will be available at:

- **Base URL:** `http://localhost:8000`
- **Interactive docs (Swagger UI):** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## API Endpoints

| Method | Endpoint | Description | Auth required |
|---|---|---|---|
| `GET` | `/` | Root status check | No |
| `GET` | `/health` | Health check (leaks env vars) | No |
| `POST` | `/auth/register` | Register a new user | No |
| `POST` | `/auth/login` | Login and receive token | No |
| `GET` | `/auth/users` | List all users | No ⚠️ |
| `POST` | `/api/items` | Create an item | No |
| `GET` | `/api/items/{id}` | Get item by ID | No |
| `DELETE` | `/api/items/{id}` | Delete item by ID | No ⚠️ |
| `GET` | `/api/items/export` | Export all items | No ⚠️ |

---

## Intentional Vulnerabilities

The following flaws are deliberately present for SAST demonstration purposes. Each maps to an [OWASP Top 10 (2021)](https://owasp.org/Top10/) category.

| Flaw | Location | OWASP Category | Severity |
|---|---|---|---|
| Hardcoded credentials | `database.py`, `auth.py` | A07: Identification Failures | 🔴 Critical |
| SQL Injection (f-string queries) | `routes/users.py`, `routes/items.py` | A03: Injection | 🔴 Critical |
| Weak hashing — MD5 | `auth.py` | A02: Cryptographic Failures | 🔴 Critical |
| Hardcoded admin backdoor | `auth.py` | A07: Identification Failures | 🔴 Critical |
| Tokens that never expire | `auth.py` | A07: Identification Failures | 🟠 Major |
| Environment variable leak | `main.py` | A05: Security Misconfiguration | 🟠 Major |
| Open CORS policy | `main.py` | A05: Security Misconfiguration | 🟠 Major |
| Missing authorization checks | `routes/users.py`, `routes/items.py` | A01: Broken Access Control | 🟠 Major |
| Silent exception swallowing | `auth.py` | A04: Insecure Design | 🟠 Major |
| Dead code | `routes/users.py` | — | 🟡 Minor |

---

## SonarQube Analysis

### 1. Start SonarQube

```bash
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
```

Wait ~60 seconds, then open `http://localhost:9000` (default credentials: `admin` / `admin`).

### 2. Create a Project & Token

1. Click **Create a local project**
2. Project key: `vuln-fapi`
3. Generate an authentication token and copy it

### 3. Run the Scanner

```bash
docker run --rm \
  -e SONAR_HOST_URL="http://host.docker.internal:9000" \
  -e SONAR_TOKEN="YOUR_TOKEN" \
  -v "$(pwd):/usr/src" \
  sonarsource/sonar-scanner-cli
```

> **Windows PowerShell:** replace `$(pwd)` with `${PWD}`  
> **Windows CMD:** replace `$(pwd)` with `%cd%`

Results will appear on the SonarQube dashboard immediately after the scan completes.
