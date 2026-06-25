# Notes REST API

A Flask REST API with MySQL, containerized with Docker and a full GitLab CI/CD pipeline.

## Prerequisites
- Python 3.11+
- MySQL
- Docker (optional)

## Setup

### 1. Clone the repo
git clone https://gitlab.com/ANIKETPUNDEER/notes-api.git
cd notes-api

### 2. Create the database
Login to MySQL and run:
CREATE DATABASE notesdb;
USE notesdb;
CREATE TABLE notes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

### 3. Set environment variables
export DB_USER=your_mysql_username
export DB_PASSWORD=your_mysql_password

### 4. Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### 5. Run the server
python app.py

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /notes | Create a note |
| GET | /notes | Get all notes |
| GET | /notes/<id> | Get a note |
| PUT | /notes/<id> | Update a note |
| DELETE | /notes/<id> | Delete a note |
| GET | /health | Health check |

## Run with Docker
docker build -t notes-api .
docker run -p 5000:5000 \
  -e DB_HOST=your_host \
  -e DB_USER=your_user \
  -e DB_PASSWORD=your_password \
  -e DB_NAME=notesdb \
  notes-api