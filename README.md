# CodeCraftHub - Simple REST API for Course Tracking #
**CodeCraftHub is a beginner-friendly learning platform built with Flask. It helps developers track courses they want to learn. All data is stored in a lightweight JSON text file (no database). There is no authentication or user management — the goal is to learn REST API basics and how to perform CRUD operations against a small JSON “database.”**

-------

### 1) Project overview and description ###

- A minimal REST API built with Python and Flask.
- Stores course data in a JSON file (no external database).
- Each course tracks:
- id (auto-generated)
- name
- description
- target_date (YYYY-MM-DD)
- status (Not Started, In Progress, Completed)
- Endpoints support common CRUD operations (Create, Read, Update, Delete) with simple input validation.
- Great for learning REST concepts like HTTP methods, status codes, and payload validation.

-------

### 2) Features ### 

- Lightweight JSON-based storage (no database setup).
- Fully RESTful API with standard HTTP methods:
- GET to read data
- POST to create
- PATCH to partially update
- DELETE to remove
- Input validation for required fields, date format, and status values.
- Simple in-memory locking to help avoid concurrent write issues in a basic setup.
- No authentication or user management (perfect for learning).

-------

### 3) Installation instructions (step-by-step) ### 

Prerequisites:

- Python 3.8+ (recommended)
- pip (comes with Python)
1. Download or clone the project files (CodeCraftHub).

2. (Optional but recommended) Create a virtual environment

- macOS/Linux:
    - python3 -m venv venv
    - source venv/bin/activate
- Windows:
    - python -m venv venv
    - venv\Scripts\activate

1. Install dependencies

- If you have a requirements.txt provided:
    - pip install -r requirements.txt
- Or install Flask directly:
    - pip install flask

1. Prepare the data storage

- Create the data folder and an empty JSON file:
    - mkdir -p data
    - printf '[]\n' > data/courses.json
    - (On Windows) mkdir data && echo [] > data\courses.json

1. Run the application

- In the project root, run:
    - python app.py
- The server starts on http://127.0.0.1:5000

Notes:

- The code initializes the data file on startup if it doesn’t exist.
- The JSON file stores an array of course objects.

### 4) How to run the application ### 

- Start the server:
    - python app.py
- Access the API at:
    - http://127.0.0.1:5000/courses
    - Other endpoints follow the pattern /courses or /courses/<id>

-------

### 5) API endpoints documentation (with examples) ### 

All endpoints operate on the following course data structure:

- id: integer (auto-generated)
- name: string
- description: string
- target_date: string (YYYY-MM-DD)
- status: one of "Not Started", "In Progress", "Completed"

Endpoints

- GET /courses

    - Description: Get the list of all courses
    - Response: 200 OK with JSON array
    - Example response: [ { "id": 1, "name": "Intro to Python", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "Not Started" } ]

- GET /courses/<id>

    - Description: Get a single course by id
    - Response: 200 OK if found, 404 Not Found if not
    - Example response (id=1): { "id": 1, "name": "Intro to Python", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "Not Started" }

- POST /courses

    - Description: Create a new course
    - Request body (JSON): { "name": "Intro to Python", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "Not Started" }
    - Response: 201 Created with the new course including its id
    - Example response: { "id": 1, "name": "Intro to Python", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "Not Started" }

- PATCH /courses/<id>

    - Description: Update one or more fields of a course (partial update)
    - Request body (JSON) - you can send any subset of fields: { "name": "Intro to Python (Updated)", "status": "In Progress" }
    - Response: 200 OK with the updated course
    - Example response: { "id": 1, "name": "Intro to Python (Updated)", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "In Progress" }

- DELETE /courses/<id>

    - Description: Delete a course by id
    - Response: 200 OK with a confirmation and the deleted course
    - Example response: { "message": "Course deleted", "course": { "id": 1, "name": "Intro to Python", "description": "Learn the basics of Python.", "target_date": "2026-08-31", "status": "In Progress" } }

Notes on validation and errors:

- POST must include all fields: name, description, target_date (YYYY-MM-DD), status.
- target_date must be a valid date in YYYY-MM-DD.
- status must be one of: Not Started, In Progress, Completed.
- GET, PATCH, DELETE for a non-existent id return 404 with {"error": "Course not found"}.
- PATCH will validate any provided fields; invalid values return 400 with a descriptive error.

-------

### 6) Testing instructions ### 

Basic manual testing with curl (run against http://127.0.0.1:5000):

- List all courses

    - curl -s http://127.0.0.1:5000/courses

- Create a new course

- curl -X POST http://127.0.0.1:5000/courses
    -H "Content-Type: application/json"
    -d '{"name":"Intro to Python","description":"Learn the basics of Python.","target_date":"2026-08-31","status":"Not Started"}'

- Get a course by id

    - curl http://127.0.0.1:5000/courses/1

- Update a course (partial)

    - curl -X PATCH http://127.0.0.1:5000/courses/1
    -H "Content-Type: application/json"
    -d '{"status":"In Progress"}'

- Delete a course

    - curl -X DELETE http://127.0.0.1:5000/courses/1

Tips:

- If you have jq installed, you can pretty-print responses:
    - curl ... | jq
- You can create a simple script to run a series of tests automatically.

Optional: You can add a test script (test.sh) to automate the above steps and print PASS/FAIL messages.

-------

### 7) Troubleshooting common issues ### 

- Server won’t start or port is in use

    - Verify you don’t have another Python process using port 5000.
    - Change the port by modifying the app.py if needed or run with a different port.

- JSON file is missing or unreadable

    - Ensure data/courses.json exists and contains a valid JSON array (e.g., []).

- Permission errors writing to data/courses.json

    - Make sure the process has write permissions to the data directory.

- Invalid JSON in requests

    - Ensure you send valid JSON in the request body and set Content-Type: application/json.

- Validation errors (400) with helpful messages

    - Review the error message in the response for what needs to be fixed (e.g., missing fields, invalid date format, invalid status).

- Non-existent course (404)

    - Confirm you’re using the correct id from the GET or POST response.

- Concurrency and data consistency

    - This is a simple learning project. For production-like behavior, consider adding more robust locking or migrating to a proper database.

-------

### 8) Project structure explanation ###

- CodeCraftHub/ (root)
    - app.py
        - The main Flask application that defines routes for all API endpoints, validation logic, and data persistence to the JSON file.
    - data/
        - courses.json
            - JSON file that stores the list of course objects. This is our lightweight “database.”
    - requirements.txt (optional)
        - A list of Python dependencies. For example:
            - Flask
    - README.md
        - This file describing how to use the project, API details, testing steps, etc.

How the data flow works (simple view):

- Client sends an HTTP request (GET/POST/PATCH/DELETE) to an endpoint.
- app.py loads the current list of courses from data/courses.json.
- Validation runs on input data (for POST/PATCH).
- If data is valid, the in-memory list is updated and written back to data/courses.json.
- The server responds with appropriate HTTP status codes and JSON data.
-------

If you’d like, I can tailor this README with additional screenshots, a quick starter CLI script to create a sample course, or add a small contribution guide for future enhancements.