# mini-RAG-App

This is a minimal implementation of RAG model for guestion answering.



# Reqirements 

Operating System: Linux (recommended via WSL on Windows)

Python Version: Python 3.8 or higher

Package Manager: Conda (Miniconda)

Official Python version support: https://devguide.python.org/versions/

Miniconda documentation: https://docs.conda.io/en/latest/miniconda.html

# Install  Python using MiniConda
1) crate new env using sollwing command:

$conda create -n mini-RAG-App

Activate the Environment:

$conda activate mini-RAG-App

## insatall requierments.txt Pakages

$ pip install -r requiremnets.txt


## Setup .env variables

$ cp .env.example variables

Set your  enviroment varibles in the '.env' like 'OPENIA_API_KEY'


## Run FastAPI Server 

uvicorn main:app --reload --host 0.0.0.0 --port 8000
## POSTMAN Collection 

Download POSTMAN coolection from [(assets/Postman.lnk)]


## Run Docker Compose Services
 
 $ cd docker
 $ cp .env.example .env

 ubdate '.env' with eour credentails

 
