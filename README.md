# FastAPI Student API - Python Console Consumer App

This project contains a Python console application that consumes your FastAPI Student API.

## 1. Required API Endpoints

Your FastAPI API should have these endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check whether API is running |
| GET | `/students` | Get all students |
| GET | `/students/{student_id}` | Get one student |
| POST | `/students` | Create student |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |

## 2. Folder Structure

```text
fastapi_student_console_client/
│
├── consumer_app.py
├── requirements.txt
└── README.md
```

## 3. First Run the FastAPI API

Keep your FastAPI code in a file named:

```text
main.py
```

Then run:

```bash
uvicorn main:app --reload
```

Your API should run at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## 4. Create Virtual Environment

Open terminal inside this console client folder.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

## 5. Install Required Package

```bash
pip install -r requirements.txt
```

## 6. Run Console App

```bash
python consumer_app.py
```

## 7. Menu Options

After running the app, you will see:

```text
FastAPI Student API - Console Client
------------------------------------------------------------
1. Check API Home
2. Get All Students
3. Get Student By ID
4. Create New Student
5. Update Student
6. Delete Student
0. Exit
------------------------------------------------------------
```

## 8. Important Note

This console app uses this default API URL:

```python
BASE_URL = "http://127.0.0.1:8000"
```

If your FastAPI application runs on a different port, update the `BASE_URL` in `consumer_app.py`.