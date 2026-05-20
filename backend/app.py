import os
from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor
import boto3
from datetime import datetime

app = Flask(__name__)

# Database config
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'postgres')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASS = os.getenv('DB_PASS', 'postgres')
DB_PORT = os.getenv('DB_PORT', '5432')

# S3 config
S3_BUCKET = os.getenv('S3_BUCKET', 'team-report-storage')
S3_REGION = os.getenv('S3_REGION', 'us-east-1')

s3_client = boto3.client('s3', region_name=S3_REGION)

def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )

# --- Employee APIs ---
@app.route('/employees', methods=['POST'])
def create_employee():
    data = request.json
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("INSERT INTO employees (name, email) VALUES (%s, %s) RETURNING *", (data['name'], data['email']))
        emp = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify(emp), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/employees', methods=['GET'])
def get_employees():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM employees")
    emps = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(emps), 200

# --- Team APIs ---
@app.route('/teams', methods=['POST'])
def create_team():
    data = request.json
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("INSERT INTO teams (team_name) VALUES (%s) RETURNING *", (data['team_name'],))
        team = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify(team), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/teams', methods=['GET'])
def get_teams():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM teams")
    teams = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(teams), 200

# --- Employee-Team Mapping APIs ---
@app.route('/teams/<int:teamId>/employees/<int:employeeId>', methods=['POST'])
def add_employee_to_team(teamId, employeeId):
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("INSERT INTO employee_teams (employee_id, team_id) VALUES (%s, %s) RETURNING *", (employeeId, teamId))
        mapping = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify(mapping), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/teams/<int:teamId>/employees', methods=['GET'])
def get_employees_in_team(teamId):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT e.id, e.name, e.email, et.assigned_at
        FROM employees e
        JOIN employee_teams et ON e.id = et.employee_id
        WHERE et.team_id = %s
    """, (teamId,))
    emps = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(emps), 200

@app.route('/employees/<int:employeeId>/teams', methods=['GET'])
def get_teams_for_employee(employeeId):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
        SELECT t.id, t.team_name, et.assigned_at
        FROM teams t
        JOIN employee_teams et ON t.id = et.team_id
        WHERE et.employee_id = %s
    """, (employeeId,))
    teams = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(teams), 200

# --- Report APIs ---
@app.route('/upload-report', methods=['POST'])
def upload_report():
    data = request.json
    team_id = data.get('team_id')
    employee_id = data.get('employee_id')
    file_name = data.get('file_name')
    
    # BONUS: File upload validation
    allowed_extensions = ['.csv', '.txt', '.json', '.pdf']
    if not any(file_name.endswith(ext) for ext in allowed_extensions):
        return jsonify({'error': 'Invalid file type. Allowed types are: ' + ', '.join(allowed_extensions)}), 400
        
    s3_key = f"team-{team_id}/pending/{int(datetime.now().timestamp())}_{file_name}"
    
    # BONUS: Use presigned URLs
    try:
        presigned_url = s3_client.generate_presigned_url('put_object',
            Params={'Bucket': S3_BUCKET, 'Key': s3_key, 'ContentType': 'application/octet-stream'},
            ExpiresIn=3600
        )
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("""
            INSERT INTO reports (team_id, uploaded_by, file_name, s3_key, status)
            VALUES (%s, %s, %s, %s, 'pending')
            RETURNING *
        """, (team_id, employee_id, file_name, s3_key))
        report = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        return jsonify({
            'message': 'Report metadata stored. Please upload file using the presigned URL.',
            'report': report,
            'upload_url': presigned_url
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/reports', methods=['GET'])
def get_reports():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM reports")
    reports = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(reports), 200

@app.route('/teams/<int:teamId>/reports', methods=['GET'])
def get_team_reports(teamId):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM reports WHERE team_id = %s", (teamId,))
    reports = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(reports), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
