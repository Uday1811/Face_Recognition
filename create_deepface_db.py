"""Create deepface database in PostgreSQL"""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import getpass

print("="*60)
print("Create DeepFace Database")
print("="*60)
print()

# Get credentials
username = input("Username [postgres]: ").strip() or "postgres"
password = getpass.getpass("Password: ")
host = input("Host [localhost]: ").strip() or "localhost"
port = input("Port [5432]: ").strip() or "5432"

print()
print("Connecting to PostgreSQL...")

try:
    # Connect to default postgres database
    conn = psycopg2.connect(
        dbname='postgres',
        user=username,
        password=password,
        host=host,
        port=port
    )
    
    # Set autocommit mode for database creation
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    
    cursor = conn.cursor()
    
    # Check if deepface database exists
    cursor.execute("SELECT 1 FROM pg_database WHERE datname='deepface'")
    exists = cursor.fetchone()
    
    if exists:
        print("✓ Database 'deepface' already exists")
    else:
        print("Creating database 'deepface'...")
        cursor.execute("CREATE DATABASE deepface")
        print("✓ Database 'deepface' created successfully!")
    
    cursor.close()
    conn.close()
    
    print()
    print("="*60)
    print("Database Setup Complete!")
    print("="*60)
    print()
    print("Your connection details:")
    print(f"  Username: {username}")
    print(f"  Password: {'*' * len(password)}")
    print(f"  Host: {host}")
    print(f"  Port: {port}")
    print(f"  Database: deepface")
    print()
    
    # Create connection string
    connection_string = f"postgresql://{username}:{password}@{host}:{port}/deepface"
    
    # Update .env file
    import os
    env_path = os.path.join("deepface", "api", ".env")
    
    print(f"Updating configuration file: {env_path}")
    
    # Read existing content
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            lines = f.readlines()
    else:
        lines = []
    
    # Update or add connection string
    updated_uri = False
    updated_type = False
    
    for i, line in enumerate(lines):
        if line.startswith("DEEPFACE_POSTGRES_URI="):
            lines[i] = f"DEEPFACE_POSTGRES_URI={connection_string}\n"
            updated_uri = True
        elif line.startswith("DEEPFACE_DATABASE_TYPE="):
            lines[i] = "DEEPFACE_DATABASE_TYPE=postgres\n"
            updated_type = True
    
    if not updated_type:
        lines.insert(0, "DEEPFACE_DATABASE_TYPE=postgres\n")
    if not updated_uri:
        lines.append(f"DEEPFACE_POSTGRES_URI={connection_string}\n")
    
    # Write back
    with open(env_path, 'w') as f:
        f.writelines(lines)
    
    print(f"✓ Configuration saved!")
    print()
    print("="*60)
    print("Next Steps:")
    print("="*60)
    print()
    print("1. Restart the DeepFace API server:")
    print("   - Press CTRL+C in the server terminal")
    print("   - Run: python run_api.py")
    print()
    print("2. Test the database connection:")
    print("   python test_db_connection.py")
    print()
    
except Exception as e:
    print(f"✗ Error: {e}")
    print()
    print("Please check:")
    print("- Password is correct")
    print("- PostgreSQL is running")
    print("- Connection details are correct")
