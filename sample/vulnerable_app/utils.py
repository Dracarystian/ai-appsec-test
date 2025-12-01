"""Utility functions with command injection vulnerabilities."""

import os
import subprocess
import shlex
from flask import request

def process_file(filename):
    """Vulnerable to command injection."""
    # VULNERABLE: Direct command execution with user input
    os.system(f"cat {filename}")  # Line 10 - Command Injection vulnerability

def backup_database():
    """Another command injection vulnerability."""
    backup_name = request.args.get('backup_name', 'backup')
    
    # VULNERABLE: Shell injection through subprocess
    subprocess.call(f"mysqldump database > {backup_name}.sql", shell=True)  # Line 16 - Command Injection

def convert_file():
    """Command injection in file conversion."""
    input_file = request.form.get('input_file', '')
    output_file = request.form.get('output_file', '')
    
    # VULNERABLE: Unsanitized input in command
    cmd = f"convert {input_file} {output_file}"  # Line 23 - Command Injection
    os.system(cmd)

def safe_file_operation(filename):
    """Safe file operation using proper escaping."""
    # SAFE: Using shlex.quote for proper escaping
    safe_filename = shlex.quote(filename)  # Line 29 - Safe
    subprocess.run(['cat', safe_filename], check=True)

def another_safe_operation():
    """Safe subprocess call without shell."""
    files = request.json.get('files', [])
    
    # SAFE: Using list instead of shell=True
    subprocess.run(['ls', '-la'] + files, shell=False)  # Line 36 - Safe