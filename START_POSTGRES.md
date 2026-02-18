# How to Start PostgreSQL and Find Your Credentials

## ✅ Found: PostgreSQL 18 is installed at:
`C:\Program Files\PostgreSQL\18`

## ⚠️ Issue: PostgreSQL service is not running

---

## Step 1: Start PostgreSQL Service

### Method A: Using Services (Easiest)

1. Press `Windows + R`
2. Type: `services.msc` and press Enter
3. Find service named: `postgresql-x64-18` or `PostgreSQL 18`
4. Right-click → Start
5. (Optional) Right-click → Properties → Set "Startup type" to "Automatic"

### Method B: Using Command Prompt (Admin)

1. Open Command Prompt as Administrator
2. Run:
```cmd
net start postgresql-x64-18
```

### Method C: Using PowerShell (Admin)

```powershell
Start-Service postgresql-x64-18
```

---

## Step 2: Find Your Password

### Option 1: Check pgAdmin (Recommended)

1. Open **pgAdmin 4** (should be installed with PostgreSQL)
   - Look in Start Menu: "pgAdmin 4"
   - Or run: `C:\Program Files\PostgreSQL\18\pgAdmin 4\bin\pgAdmin4.exe`

2. When pgAdmin opens, it may ask for a master password
   - This is the password you set during installation

3. In pgAdmin, look at saved servers:
   - Expand "Servers" in the left panel
   - Right-click on "PostgreSQL 18" → Properties
   - The username is usually: `postgres`

### Option 2: Try Default Password

Common default passwords people use:
- `postgres`
- `admin`
- `password`
- `root`
- (empty password)

### Option 3: Reset Password (If you forgot)

1. **Stop PostgreSQL service** (if running)

2. **Edit pg_hba.conf** file:
   - Location: `C:\Program Files\PostgreSQL\18\data\pg_hba.conf`
   - Open with Notepad (as Administrator)
   
3. **Find these lines:**
   ```
   # IPv4 local connections:
   host    all             all             127.0.0.1/32            scram-sha-256
   ```

4. **Change to:**
   ```
   # IPv4 local connections:
   host    all             all             127.0.0.1/32            trust
   ```

5. **Save and restart PostgreSQL service**

6. **Connect without password:**
   ```cmd
   cd "C:\Program Files\PostgreSQL\18\bin"
   psql -U postgres
   ```

7. **Reset password:**
   ```sql
   ALTER USER postgres PASSWORD 'your_new_password';
   \q
   ```

8. **Change pg_hba.conf back to `scram-sha-256`**

9. **Restart PostgreSQL service**

---

## Step 3: Test Connection

Once PostgreSQL is running, test the connection:

```cmd
cd "C:\Program Files\PostgreSQL\18\bin"
psql -U postgres -h localhost -p 5432
```

Enter your password when prompted.

If successful, you'll see:
```
postgres=#
```

---

## Step 4: Create DeepFace Database

Once connected to PostgreSQL:

```sql
CREATE DATABASE deepface;
\l
\q
```

---

## Step 5: Update DeepFace Configuration

Edit: `deepface/api/.env`

Update with your credentials:
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:YOUR_PASSWORD@localhost:5432/deepface
```

Example:
```env
DEEPFACE_POSTGRES_URI=postgresql://postgres:mypassword@localhost:5432/deepface
```

---

## Step 6: Restart DeepFace API

```bash
python run_api.py
```

---

## Quick Reference

**Default Credentials:**
- Username: `postgres`
- Password: (set during installation)
- Host: `localhost`
- Port: `5432`
- Database: `deepface` (create this)

**PostgreSQL Paths:**
- Installation: `C:\Program Files\PostgreSQL\18`
- Data: `C:\Program Files\PostgreSQL\18\data`
- Bin: `C:\Program Files\PostgreSQL\18\bin`
- Config: `C:\Program Files\PostgreSQL\18\data\pg_hba.conf`

**Useful Commands:**
```cmd
# Start service
net start postgresql-x64-18

# Stop service
net stop postgresql-x64-18

# Check if running
sc query postgresql-x64-18

# Connect to PostgreSQL
"C:\Program Files\PostgreSQL\18\bin\psql" -U postgres

# List databases
\l

# Connect to database
\c deepface

# List tables
\dt

# Exit
\q
```

---

## Troubleshooting

### "Service not found"
- Check exact service name in Services (services.msc)
- It might be: `postgresql-x64-18`, `PostgreSQL 18`, or similar

### "Password authentication failed"
- Try pgAdmin to see saved password
- Reset password using the steps above

### "Could not connect to server"
- Make sure PostgreSQL service is running
- Check Windows Firewall isn't blocking port 5432

### "Database does not exist"
- Create it first: `CREATE DATABASE deepface;`

---

## Need Help?

1. Start PostgreSQL service first
2. Open pgAdmin to find/test credentials
3. Create the `deepface` database
4. Update the `.env` file with your credentials
5. Restart the DeepFace API server
