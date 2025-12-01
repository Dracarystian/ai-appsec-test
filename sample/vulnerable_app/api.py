"""API endpoints with SSRF vulnerabilities."""

import requests
import urllib.request
from flask import request, jsonify

def fetch_external_data():
    """Vulnerable to SSRF attacks."""
    target_url = request.json.get('url', '')
    
    # VULNERABLE: No URL validation or whitelist
    response = requests.get(target_url, timeout=10)  # Line 11 - SSRF vulnerability
    
    return response.json()

def download_file():
    """Another SSRF vulnerability."""
    file_url = request.args.get('file_url', '')
    
    # VULNERABLE: Direct URL access
    with urllib.request.urlopen(file_url) as response:  # Line 19 - SSRF vulnerability
        content = response.read()
    
    return content

def safe_api_call():
    """Safe API call with URL validation."""
    url = request.json.get('url', '')
    
    # SAFE: URL validation
    allowed_hosts = ['api.example.com', 'trusted-service.com']
    if not any(host in url for host in allowed_hosts):  # Line 29 - Safe validation
        return jsonify({'error': 'URL not allowed'}), 400
    
    response = requests.get(url, timeout=5)
    return response.json()