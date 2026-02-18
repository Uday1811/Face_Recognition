"""Complete status check for DeepFace setup"""
import requests
import os
import sys

def check_api_server():
    """Check if API server is running"""
    try:
        response = requests.get("http://localhost:5005/", timeout=5)
        return True, response.status_code
    except:
        return False, None

def check_database_config():
    """Check if database is configured"""
    env_path = os.path.join("deepface", "api", ".env")
    if not os.path.exists(env_path):
        return False, "No .env file"
    
    with open(env_path, 'r') as f:
        content = f.read()
    
    has_uri = 'DEEPFACE_POSTGRES_URI=' in content
    has_type = 'DEEPFACE_DATABASE_TYPE=' in content
    
    if has_uri:
        return True, "Configured"
    return False, "Not configured"

def check_database_connection():
    """Check if database is accessible"""
    env_path = os.path.join("deepface", "api", ".env")
    if not os.path.exists(env_path):
        return False, "No config"
    
    try:
        with open(env_path, 'r') as f:
            for line in f:
                if line.startswith('DEEPFACE_POSTGRES_URI='):
                    connection_string = line.split('=', 1)[1].strip()
                    break
            else:
                return False, "No connection string"
        
        import psycopg2
        conn = psycopg2.connect(connection_string)
        cursor = conn.cursor()
        cursor.execute("SELECT current_database();")
        db_name = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return True, f"Connected to '{db_name}'"
    except Exception as e:
        return False, str(e)[:50]

def check_postgres_service():
    """Check if PostgreSQL service is running"""
    try:
        import subprocess
        result = subprocess.run(
            ['sc', 'query', 'postgresql-x64-18'],
            capture_output=True,
            text=True
        )
        if 'RUNNING' in result.stdout:
            return True, "Running"
        return False, "Not running"
    except:
        return False, "Unknown"

print("="*70)
print(" "*20 + "DeepFace System Status")
print("="*70)
print()

# Check PostgreSQL Service
status, msg = check_postgres_service()
icon = "✓" if status else "✗"
print(f"{icon} PostgreSQL Service: {msg}")

# Check Database Configuration
status, msg = check_database_config()
icon = "✓" if status else "✗"
print(f"{icon} Database Configuration: {msg}")

# Check Database Connection
status, msg = check_database_connection()
icon = "✓" if status else "✗"
print(f"{icon} Database Connection: {msg}")

# Check API Server
status, code = check_api_server()
icon = "✓" if status else "✗"
msg = f"Running (HTTP {code})" if status else "Not running"
print(f"{icon} API Server: {msg}")

print()
print("="*70)

# Overall status
all_checks = [
    check_postgres_service()[0],
    check_database_config()[0],
    check_database_connection()[0],
    check_api_server()[0]
]

if all(all_checks):
    print("✓ ALL SYSTEMS OPERATIONAL")
    print()
    print("Your DeepFace API is ready to use!")
    print()
    print("Available endpoints:")
    print("  • http://localhost:5005/verify    - Compare two faces")
    print("  • http://localhost:5005/analyze   - Analyze facial attributes")
    print("  • http://localhost:5005/represent - Get face embeddings")
    print("  • http://localhost:5005/register  - Register face in database")
    print("  • http://localhost:5005/search    - Search for face in database")
    print()
    print("Test database operations:")
    print("  python test_db_connection.py")
else:
    print("⚠️  SOME ISSUES DETECTED")
    print()
    if not check_postgres_service()[0]:
        print("• PostgreSQL service is not running")
        print("  Fix: Start service from Services (services.msc)")
    if not check_database_config()[0]:
        print("• Database not configured")
        print("  Fix: Run 'python create_deepface_db.py'")
    if not check_database_connection()[0]:
        print("• Cannot connect to database")
        print("  Fix: Check credentials and run 'python check_db_status.py'")
    if not check_api_server()[0]:
        print("• API server is not running")
        print("  Fix: Run 'python run_api.py'")

print("="*70)
