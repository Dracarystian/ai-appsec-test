"""Database operations with SQL injection vulnerabilities."""

import sqlite3
from flask import request

class UserDatabase:
    def __init__(self, db_path='users.db'):
        self.db_path = db_path
    
    def get_user_by_id(self, user_id):
        """Vulnerable SQL query with string formatting."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # VULNERABLE: String formatting in SQL
        query = "SELECT * FROM users WHERE id = %s" % user_id  # Line 14 - SQL Injection
        cursor.execute(query)
        
        result = cursor.fetchone()
        conn.close()
        return result
    
    def search_users(self, search_term):
        """Another vulnerable SQL query."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # VULNERABLE: Direct concatenation
        sql = "SELECT * FROM users WHERE name = '" + search_term + "'"  # Line 26 - SQL Injection
        cursor.execute(sql)
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def safe_get_user(self, user_id):
        """Safe parameterized query (should not be flagged)."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # SAFE: Parameterized query
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))  # Line 38 - Safe
        
        result = cursor.fetchone()
        conn.close()
        return result