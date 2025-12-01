"""Main Flask application with various vulnerabilities."""

from flask import Flask, request, jsonify
import sqlite3
import requests
import subprocess
import os

app = Flask(__name__)

@app.route('/search')
def search_users():
    """Vulnerable to SQL Injection."""
    query = request.args.get('q', '')
    
    # VULNERABLE: Direct string concatenation
    sql = f"SELECT * FROM users WHERE name LIKE '%{query}%'"
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(sql)  # Line 16 - SQL Injection vulnerability
    results = cursor.fetchall()
    conn.close()
    
    return jsonify(results)

@app.route('/fetch_url')
def fetch_url():
    """Vulnerable to SSRF."""
    url = request.args.get('url', '')
    
    # VULNERABLE: No URL validation
    response = requests.get(url)  # Line 27 - SSRF vulnerability
    
    return response.text

@app.route('/execute')
def execute_command():
    """Vulnerable to Command Injection."""
    cmd = request.args.get('cmd', '')
    
    # VULNERABLE: Direct command execution
    result = os.system(f"echo {cmd}")  # Line 36 - Command Injection vulnerability
    
    return f"Command executed: {result}"

if __name__ == '__main__':
    app.run(debug=True)