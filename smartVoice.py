# app.py
from flask import Flask, jsonify, request
import mysql.connector
import pandas as pd
from datetime import datetime

# ============================
# Flask App
# ============================
app = Flask(__name__)

# ============================
# Database Connection
# ============================
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',
    'database': 'SmartVoiceAssistant'
}


def get_db_connection():
    return mysql.connector.connect(**db_config)

# ============================
# API: Get All Logs
# ============================


@app.route('/api/logs', methods=['GET'])
def get_logs():
    conn = get_db_connection()
    df = pd.read_sql("SELECT l.log_id, l.command, l.response, l.timestamp, u.username "
                     "FROM command_logs l LEFT JOIN users u ON l.user_id = u.user_id", conn)
    conn.close()
    logs = df.to_dict(orient='records')
    return jsonify(logs)

# ============================
# API: Top Users
# ============================


@app.route('/api/top_users', methods=['GET'])
def top_users():
    conn = get_db_connection()
    df = pd.read_sql("SELECT u.username, COUNT(l.log_id) AS commands_count "
                     "FROM users u LEFT JOIN command_logs l ON u.user_id = l.user_id "
                     "GROUP BY u.username ORDER BY commands_count DESC LIMIT 10", conn)
    conn.close()
    return jsonify(df.to_dict(orient='records'))

# ============================
# API: Pending Reminders
# ============================


@app.route('/api/reminders', methods=['GET'])
def get_reminders():
    conn = get_db_connection()
    df = pd.read_sql("SELECT r.reminder_id, u.username, r.task, r.remind_time "
                     "FROM reminders r JOIN users u ON r.user_id = u.user_id "
                     "WHERE r.is_done = FALSE ORDER BY r.remind_time ASC", conn)
    conn.close()
    return jsonify(df.to_dict(orient='records'))

# ============================
# API: Analytics - Commands Over Time
# ============================


@app.route('/api/analytics', methods=['GET'])
def analytics():
    conn = get_db_connection()
    # Commands over time
    df_time = pd.read_sql("SELECT DATE(timestamp) AS log_date, COUNT(*) AS commands_count "
                          "FROM command_logs GROUP BY log_date ORDER BY log_date ASC", conn)
    # Top words
    df_words = pd.read_sql("SELECT token, COUNT(*) AS count FROM command_tokens "
                           "GROUP BY token ORDER BY count DESC LIMIT 20", conn)
    conn.close()

    result = {
        "commands_over_time": {
            "dates": df_time['log_date'].astype(str).tolist(),
            "counts": df_time['commands_count'].tolist()
        },
        "top_words": {
            "words": df_words['token'].tolist(),
            "counts": df_words['count'].tolist()
        }
    }
    return jsonify(result)

# ============================
# API: Add User
# ============================


@app.route('/api/add_user', methods=['POST'])
def add_user():
    data = request.json
    uname = data.get('username')
    email = data.get('email')
    password = data.get('password')  # Store hashed in real scenario

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.callproc('add_user', [uname, email, password])
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"status": "success", "message": "User added if not exists"})

# ============================
# API: Log Command
# ============================


@app.route('/api/log_command', methods=['POST'])
def log_command():
    data = request.json
    user_id = data.get('user_id')
    command = data.get('command')
    response = data.get('response')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.callproc('log_command', [user_id, command, response])
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"status": "success", "message": "Command logged"})

# ============================
# API: Add Reminder
# ============================


@app.route('/api/add_reminder', methods=['POST'])
def add_reminder():
    data = request.json
    user_id = data.get('user_id')
    task = data.get('task')
    remind_time = data.get('remind_time')  # Expect ISO string
    remind_time_dt = datetime.fromisoformat(remind_time)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.callproc('add_reminder', [user_id, task, remind_time_dt])
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"status": "success", "message": "Reminder added"})

# ============================
# API: Complete Reminder
# ============================


@app.route('/api/complete_reminder', methods=['POST'])
def complete_reminder():
    data = request.json
    reminder_id = data.get('reminder_id')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.callproc('complete_reminder', [reminder_id])
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"status": "success", "message": "Reminder marked as done"})


# ============================
# RUN APP
# ============================
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
