# Assignment 2 - Backend API & Docker

## 🔹 API Endpoints
- `/` → Returns Hello World
- `/data` → Returns sample JSON

## 🔹 How to Run

### Step 1: Build Image
docker build -t backend-api .

### Step 2: Run Container
docker run -p 5000:5000 backend-api

### Step 3: Test
http://localhost:5000/
http://localhost:5000/data

## 🔹 Tech Used
- Python (Flask)
- Docker