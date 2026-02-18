# How to Connect PostgreSQL Database to DeepFace

## Quick Start (3 Steps)

### Step 1: Update Connection String

Edit the file: `deepface/api/.env`

Find this line:
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:password@localhost:5432/deepface
```

Replace with your PostgreSQL credentials:
```env
DEEPFACE_POSTGRES_URI=postgresql://YOUR_USERNAME:YOUR_PASSWORD@YOUR_HOST:YOUR_PORT/YOUR_DATABASE
```

**Example:**
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:mypassword@localhost:5432/deepface
```

### Step 2: Create Database (if not exists)

Open PostgreSQL and run:
```sql
CREATE DATABASE deepface;
```

Or use pgAdmin to create a database named `deepface`.

### Step 3: Restart API Server

1. Stop the current server (press CTRL+C in the terminal)
2. Start it again:
```bash
python run_api.py
```

## Interactive Configuration (Alternative)

Run the configuration helper:
```bash
python configure_database.py
```

This will:
- Ask for your database credentials
- Test the connection
- Automatically update the .env file

## Test the Connection

After restarting the server, run:
```bash
python test_db_connection.py
```

This will:
- Register a test face in the database
- Search for the face
- Verify everything is working

## What You Need

✓ PostgreSQL installed and running
✓ A database created (e.g., `deepface`)
✓ Username and password
✓ Host and port (default: localhost:5432)

## Connection String Format

```
postgresql://[username]:[password]@[host]:[port]/[database]
```

**Components:**
- `username`: Your PostgreSQL username (e.g., postgres)
- `password`: Your PostgreSQL password
- `host`: Server address (localhost for local, or IP/domain)
- `port`: PostgreSQL port (default: 5432)
- `database`: Database name (e.g., deepface)

## Common Issues

### Issue: "Connection refused"
**Solution:** Make sure PostgreSQL is running
```bash
# Check if PostgreSQL is running
pg_isready
```

### Issue: "Database does not exist"
**Solution:** Create the database first
```sql
CREATE DATABASE deepface;
```

### Issue: "Authentication failed"
**Solution:** Check username and password are correct

### Issue: "Permission denied"
**Solution:** Grant privileges to your user
```sql
GRANT ALL PRIVILEGES ON DATABASE deepface TO your_username;
```

## Files Created

- `deepface/api/.env` - Configuration file (UPDATE THIS)
- `configure_database.py` - Interactive setup helper
- `test_db_connection.py` - Test database operations
- `DATABASE_SETUP.md` - Detailed setup guide

## Need Help?

1. Check `DATABASE_SETUP.md` for detailed instructions
2. Run `python configure_database.py` for interactive setup
3. Verify PostgreSQL is running: `pg_isready`
4. Check the API server logs for error messages
