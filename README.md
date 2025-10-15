# Stage 0 Task: Dynamic Profile Endpoint
This repository contains the solution for the stage 0 Task - Build a Dynamic Profile Endpoint

This project implements a simple, high-performace RESTful API endpoint ``(GET /me)`` using Python and FastAPI. It returns static profile information combined with a dynamic, fetched cat fact from an external API.

## Technology Stack
1. **Language**: Python 3.9+
2. **Web Framework**: FastAPI
3. **ASGI Server**: Uvicorn
4. **HTTP Client**: httpx (Asynchronous)
5. **Configuration**: python-dotenv

## Local Setup & Installation
Follow these steps to get the API running on your local machine.

1. **Prerequisites**: You must have Python 3.9+ and pip installed

2. **Clone the repository**
```bash
git clone https://github.com/DarkKnight845/Dynamic-Profile-Endpoint
````

3. **Setup Virtual Environment**
```bash
#create the venv
python3 -m venv venv

#Activate the environment
#On macOS/Linux:
source venv/bin/activate
# On windows
venv\Scripts\Activate
```

## Install dependencies
Install the required python packages
```bash
pip install -r requirements.txt
```

## Configuration (Environment Variables)
This project requires a `.env` file to securely store personal information and configuration details.

1. **Create the .env file**: Create a file named .env file to securely store personal profile information and configuration details.

2. **Required Variables**: Populate the file with your specific information
```
# profile information
MY_EMAIL="your.email@example.com"
MY_NAME="your full name"
MY_STACK="Pyhton/FastAPI"

# External API configuration
CAT_FACTS_API="https://catfact.ninja/fact"
```

## Running the API Locally
Once the environmetn is set up and the `.env` file is configured, you can start the application with uvicorn.
```
uvicorn main:app --reload --port 8000
```

## Deployed API Endpoint
The dynamic profile endpoint is hosted on Railway and is accessible at the following public URL.

**Base URL**: https://dynamic-profile-endpoint-production-3389.up.railway.app

**Profile Endpoint (GET /me):** https://dynamic-profile-endpoint-production-3389.up.railway.app/me