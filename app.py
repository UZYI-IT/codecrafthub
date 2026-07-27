# app.py
from flask import Flask, request, jsonify, render_template
import json
import os
import threading
from datetime import datetime


app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data', 'courses.json')
LOCK = threading.Lock()

def ensure_data_file():
    dirpath = os.path.dirname(DATA_FILE)
    if not os.path.exists(dirpath):
        os.makedirs(dirpath)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)

def load_data():
    with LOCK:
        with open(DATA_FILE, 'r') as f:
            try:
                data = json.load(f)
                if not isinstance(data, list):
                    data = []
            except json.JSONDecodeError:
                data = []
    return data

def save_data(data):
    with LOCK:
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)

def get_next_id(data):
    if not data:
        return 1
    max_id = max((c.get('id', 0) for c in data))
    return max_id + 1

def is_valid_status(status):
    return status in ('Not Started', 'In Progress', 'Completed')

def validate_date(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except (ValueError, TypeError):
        return False

def validate_course_payload(payload, require_all=True):
    if not isinstance(payload, dict):
        return False, 'Invalid payload'
    if require_all:
        required = ['name', 'description', 'target_date', 'status']
        for key in required:
            if key not in payload:
                return False, f'Missing field: {key}'

    if 'name' in payload and (not isinstance(payload['name'], str) or not payload['name'].strip()):
        return False, 'Invalid name'
    if 'description' in payload and (not isinstance(payload['description'], str)):
        return False, 'Invalid description'
    if 'target_date' in payload and (not isinstance(payload['target_date'], str) or not validate_date(payload['target_date'])):
        return False, 'Invalid target_date (expected YYYY-MM-DD)'
    if 'status' in payload and not is_valid_status(payload['status']):
        return False, 'Invalid status. Must be one of: Not Started, In Progress, Completed'
    return True, ''

@app.route('/api/courses', methods=['GET'])
def get_courses():
    data = load_data()
    return jsonify(data), 200

@app.route('/courses', methods=['GET'])
def show_courses():
    courses = load_data()
    #return render_template('courses.html', courses=data), 200
    return render_template('courses.html', data=jsonify(courses)), 200

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    data = load_data()
    course = next((c for c in data if c.get('id') == course_id), None)
    if course is None:
        return jsonify({'error': 'Course not found'}), 404
    return jsonify(course), 200

@app.route('/api/courses', methods=['POST'])
def create_course():
    payload = request.get_json(force=True) or {}
    valid, msg = validate_course_payload(payload, require_all=True)
    if not valid:
        return jsonify({'error': msg}), 400

    data = load_data()
    new_id = get_next_id(data)
    course = {
        'id': new_id,
        'name': payload['name'],
        'description': payload['description'],
        'target_date': payload['target_date'],
        'status': payload['status']
    }
    data.append(course)
    save_data(data)
    return jsonify(course), 201

@app.route('/api/courses/<int:course_id>', methods=['PATCH'])
def update_course(course_id):
    payload = request.get_json(force=True) or {}
    if not isinstance(payload, dict) or not payload:
        return jsonify({'error': 'No valid fields provided for update'}), 400

    data = load_data()
    idx = next((i for i, c in enumerate(data) if c.get('id') == course_id), None)
    if idx is None:
        return jsonify({'error': 'Course not found'}), 404

    course = data[idx]

    # Update fields if present, with validation
    if 'name' in payload:
        if not isinstance(payload['name'], str) or not payload['name'].strip():
            return jsonify({'error': 'Invalid name'}), 400
        course['name'] = payload['name']

    if 'description' in payload:
        if not isinstance(payload['description'], str):
            return jsonify({'error': 'Invalid description'}), 400
        course['description'] = payload['description']

    if 'target_date' in payload:
        if not isinstance(payload['target_date'], str) or not validate_date(payload['target_date']):
            return jsonify({'error': 'Invalid target_date (expected YYYY-MM-DD)'}), 400
        course['target_date'] = payload['target_date']

    if 'status' in payload:
        if not is_valid_status(payload['status']):
            return jsonify({'error': 'Invalid status. Must be one of: Not Started, In Progress, Completed'}), 400
        course['status'] = payload['status']

    data[idx] = course
    save_data(data)
    return jsonify(course), 200

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    data = load_data()
    idx = next((i for i, c in enumerate(data) if c.get('id') == course_id), None)
    if idx is None:
        return jsonify({'error': 'Course not found'}), 404
    deleted = data.pop(idx)
    save_data(data)
    return jsonify({'message': 'Course deleted', 'course': deleted}), 200

if __name__ == '__main__':
    ensure_data_file()
    app.run(debug=True)