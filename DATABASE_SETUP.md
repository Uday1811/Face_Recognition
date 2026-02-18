# PostgreSQL Database Setup for DeepFace

## Step 1: Update Database Connection

Edit the file: `deepface/api/.env`

Replace the connection string with your PostgreSQL credentials:

```env
DEEPFACE_POSTGRES_URI=postgresql://username:password@host:port/database_name
```

### Connection String Format:
```
postgresql://[username]:[password]@[host]:[port]/[database_name]
```

### Examples:

**Local PostgreSQL (default):**
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:yourpassword@localhost:5432/deepface
```

**Remote PostgreSQL:**
```env
DEEPFACE_POSTGRES_URI=postgresql://myuser:mypass@192.168.1.100:5432/deepface_db
```

**PostgreSQL with special characters in password:**
If your password contains special characters, URL-encode them:
- `@` becomes `%40`
- `#` becomes `%23`
- `$` becomes `%24`
- etc.

Example:
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:my%40pass%23word@localhost:5432/deepface
```

## Step 2: Create Database

Connect to PostgreSQL and create a database:

```sql
-- Connect to PostgreSQL
psql -U postgres

-- Create database
CREATE DATABASE deepface;

-- Grant permissions (if using different user)
GRANT ALL PRIVILEGES ON DATABASE deepface TO your_username;
```

Or use pgAdmin or any PostgreSQL client to create a database named `deepface`.

## Step 3: Install PostgreSQL Python Driver

The driver should already be installed, but if needed:

```bash
pip install psycopg2-binary
```

## Step 4: Restart the API Server

Stop the current server (CTRL+C) and restart:

```bash
python run_api.py
```

## Step 5: Verify Connection

Create a test script `test_db_connection.py`:

```python
import requests
import json

# Register a face
response = requests.post(
    "http://localhost:5005/register",
    json={
        "img": "https://raw.githubusercontent.com/serengil/deepface/master/tests/dataset/img1.jpg",
        "model_name": "Facenet"
    }
)

print("Register Response:")
print(json.dumps(response.json(), indent=2))

# Search for the face
response = requests.post(
    "http://localhost:5005/search",
    json={
        "img": "https://raw.githubusercontent.com/serengil/deepface/master/tests/dataset/img1.jpg",
        "model_name": "Facenet"
    }
)

print("\nSearch Response:")
print(json.dumps(response.json(), indent=2))
```

## Database Schema

DeepFace will automatically create the required tables:

- `embeddings` - Stores face embeddings/vectors
- Related metadata tables

## Troubleshooting

### Connection Refused
- Check if PostgreSQL is running: `pg_isready`
- Verify the port (default: 5432)
- Check firewall settings

### Authentication Failed
- Verify username and password
- Check `pg_hba.conf` for authentication method
- Ensure user has database access

### Database Does Not Exist
- Create the database first: `CREATE DATABASE deepface;`

### Permission Denied
- Grant privileges: `GRANT ALL PRIVILEGES ON DATABASE deepface TO username;`

## Alternative: Use Vector Database (pgvector)

For better performance with large-scale face recognition, use pgvector:

1. Install pgvector extension in PostgreSQL:
```sql
CREATE EXTENSION vector;
```

2. Update `.env`:
```env
DEEPFACE_DATABASE_TYPE=pgvector
DEEPFACE_POSTGRES_URI=postgresql://postgres:password@localhost:5432/deepface
```

3. Restart the API server

## Other Database Options

### MongoDB
```env
DEEPFACE_DATABASE_TYPE=mongo
DEEPFACE_MONGO_URI=mongodb://localhost:27017/deepface
```

### Weaviate
```env
DEEPFACE_DATABASE_TYPE=weaviate
DEEPFACE_WEAVIATE_URI=http://localhost:8080
```

### Neo4j
```env
DEEPFACE_DATABASE_TYPE=neo4j
DEEPFACE_NEO4J_URI=bolt://localhost:7687
```

### Pinecone
```env
DEEPFACE_DATABASE_TYPE=pinecone
DEEPFACE_PINECONE_API_KEY=your-api-key-here
```

## Quick Setup Checklist

- [ ] PostgreSQL is installed and running
- [ ] Database `deepface` is created
- [ ] Connection string is updated in `.env`
- [ ] `psycopg2-binary` is installed
- [ ] API server is restarted
- [ ] Test with register/search endpoints
