"""Interactive script to configure PostgreSQL database connection"""
import os
import sys

def get_input(prompt, default=None):
    """Get user input with optional default value"""
    if default:
        user_input = input(f"{prompt} [{default}]: ").strip()
        return user_input if user_input else default
    return input(f"{prompt}: ").strip()

def test_connection(connection_string):
    """Test PostgreSQL connection"""
    try:
        import psycopg2
        conn = psycopg2.connect(connection_string)
        conn.close()
        return True, "Connection successful!"
    except Exception as e:
        return False, str(e)

def main():
    print("="*60)
    print("DeepFace PostgreSQL Database Configuration")
    print("="*60)
    print()
    
    # Get database details
    print("Enter your PostgreSQL connection details:")
    print()
    
    host = get_input("Host", "localhost")
    port = get_input("Port", "5432")
    database = get_input("Database name", "deepface")
    username = get_input("Username", "postgres")
    password = get_input("Password")
    
    # Build connection string
    connection_string = f"postgresql://{username}:{password}@{host}:{port}/{database}"
    
    print()
    print("Connection string:")
    print(f"postgresql://{username}:****@{host}:{port}/{database}")
    print()
    
    # Test connection
    print("Testing connection...")
    success, message = test_connection(connection_string)
    
    if success:
        print(f"✓ {message}")
        print()
        
        # Update .env file
        env_path = os.path.join("deepface", "api", ".env")
        
        # Read existing .env or create new
        env_content = []
        if os.path.exists(env_path):
            with open(env_path, 'r') as f:
                env_content = f.readlines()
        
        # Update or add connection string
        updated = False
        for i, line in enumerate(env_content):
            if line.startswith("DEEPFACE_POSTGRES_URI="):
                env_content[i] = f"DEEPFACE_POSTGRES_URI={connection_string}\n"
                updated = True
                break
        
        if not updated:
            env_content.append(f"\nDEEPACE_POSTGRES_URI={connection_string}\n")
        
        # Write back
        with open(env_path, 'w') as f:
            f.writelines(env_content)
        
        print(f"✓ Configuration saved to {env_path}")
        print()
        print("Next steps:")
        print("1. Restart the API server: python run_api.py")
        print("2. Test with: python test_db_connection.py")
        
    else:
        print(f"✗ Connection failed: {message}")
        print()
        print("Please check:")
        print("- PostgreSQL is running")
        print("- Database exists (CREATE DATABASE deepface;)")
        print("- Username and password are correct")
        print("- Host and port are correct")
        print("- Firewall allows connection")
        sys.exit(1)

if __name__ == "__main__":
    main()
