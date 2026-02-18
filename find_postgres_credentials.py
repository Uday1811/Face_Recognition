"""Helper script to find PostgreSQL installation and credentials"""
import os
import subprocess
import platform

print("="*60)
print("Finding PostgreSQL Installation and Credentials")
print("="*60)
print()

# Check if PostgreSQL is installed
print("1. Checking PostgreSQL installation...")
print()

try:
    # Try to get PostgreSQL version
    result = subprocess.run(['psql', '--version'], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"✓ PostgreSQL is installed: {result.stdout.strip()}")
    else:
        print("✗ PostgreSQL command not found")
except FileNotFoundError:
    print("✗ PostgreSQL is not in PATH")
    print("  Try adding PostgreSQL bin directory to PATH")

print()

# Check if PostgreSQL service is running
print("2. Checking if PostgreSQL is running...")
print()

try:
    if platform.system() == "Windows":
        result = subprocess.run(['sc', 'query', 'postgresql-x64-16'], capture_output=True, text=True)
        if 'RUNNING' in result.stdout:
            print("✓ PostgreSQL service is running")
        else:
            # Try other common service names
            for service_name in ['postgresql-x64-15', 'postgresql-x64-14', 'postgresql-x64-13', 'PostgreSQL']:
                result = subprocess.run(['sc', 'query', service_name], capture_output=True, text=True)
                if 'RUNNING' in result.stdout:
                    print(f"✓ PostgreSQL service '{service_name}' is running")
                    break
            else:
                print("✗ PostgreSQL service not found or not running")
                print("  Start it from Services (services.msc) or pgAdmin")
except Exception as e:
    print(f"Could not check service status: {e}")

print()

# Common PostgreSQL locations on Windows
print("3. Common PostgreSQL installation paths:")
print()
common_paths = [
    r"C:\Program Files\PostgreSQL",
    r"C:\PostgreSQL",
    r"C:\Program Files (x86)\PostgreSQL",
]

for path in common_paths:
    if os.path.exists(path):
        print(f"✓ Found: {path}")
        # List versions
        try:
            versions = os.listdir(path)
            for version in versions:
                version_path = os.path.join(path, version)
                if os.path.isdir(version_path):
                    print(f"  - Version: {version}")
                    data_path = os.path.join(version_path, "data")
                    if os.path.exists(data_path):
                        print(f"    Data directory: {data_path}")
        except:
            pass
    else:
        print(f"✗ Not found: {path}")

print()

# Default credentials information
print("4. Default PostgreSQL Credentials:")
print()
print("  Default Username: postgres")
print("  Default Port: 5432")
print("  Default Host: localhost")
print()
print("  ⚠️  Password: Set during PostgreSQL installation")
print("     (You need to remember what you set during installation)")
print()

# How to find/reset password
print("5. How to Find or Reset Your Password:")
print()
print("  Option A: Check installation notes")
print("    - Look for installation documentation")
print("    - Check any saved installation logs")
print()
print("  Option B: Try connecting without password (if trust auth enabled)")
print("    - Run: psql -U postgres")
print()
print("  Option C: Reset password (requires admin access)")
print("    1. Open Command Prompt as Administrator")
print("    2. Run: psql -U postgres")
print("    3. If connected, run: ALTER USER postgres PASSWORD 'new_password';")
print()
print("  Option D: Check pgAdmin")
print("    - Open pgAdmin (if installed)")
print("    - Saved connections may have credentials")
print()

# Try to connect with common defaults
print("6. Testing common connection attempts...")
print()

common_configs = [
    ("postgres", "", "localhost", "5432"),
    ("postgres", "postgres", "localhost", "5432"),
    ("postgres", "admin", "localhost", "5432"),
]

for username, password, host, port in common_configs:
    try:
        import psycopg2
        conn_str = f"postgresql://{username}:{password}@{host}:{port}/postgres"
        conn = psycopg2.connect(conn_str)
        conn.close()
        print(f"✓ Successfully connected with:")
        print(f"  Username: {username}")
        print(f"  Password: {'(empty)' if not password else password}")
        print(f"  Host: {host}")
        print(f"  Port: {port}")
        print()
        print("Use these credentials in your .env file!")
        break
    except:
        pass
else:
    print("✗ Could not connect with common default credentials")
    print("  You need to provide your actual password")

print()
print("="*60)
print("Next Steps:")
print("="*60)
print()
print("1. If you found your credentials above, update the .env file:")
print("   deepface/api/.env")
print()
print("2. If you don't remember your password:")
print("   - Try opening pgAdmin (it may have saved credentials)")
print("   - Or reset the password using psql as administrator")
print()
print("3. To test connection with your credentials:")
print("   psql -U postgres -h localhost -p 5432")
print()
