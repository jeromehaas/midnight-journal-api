# [SERVER] Midnight Journal

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)

Small Flask API for creating and listing boards, backed by PostgreSQL.

This repository contains the server for the Midnight Journal application. The server provides a structured API for managing journal-related data and uses SQLAlchemy for database interaction.

Data is stored in encrypted form before being persisted, helping protect sensitive journal content. The API is designed to be straightforward and reliable, supporting the UI with clear and predictable endpoints while keeping the overall system easy to work with.

## Requirements
- Python
- Flask
- SQLAlchemy
- A reachable PostgreSQL database

## Installation
Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Initialize the database
Before starting the server for the first time, create the tables:

```bash
flask init-db
```

## Run the server
Start the development server:

```bash
flask run
```
