# Deploy to Render - Quick Start

## ✅ Code is Ready!

Your code has been pushed to GitHub with Render deployment configuration.

Repository: https://github.com/Uday1811/Face_Recognition

## 🚀 Deploy Now (3 Steps)

### Step 1: Create Render Account
1. Go to https://render.com
2. Click "Get Started"
3. Sign up with your GitHub account

### Step 2: Deploy from GitHub
1. Click "New +" button (top right)
2. Select "Web Service"
3. Click "Connect GitHub"
4. Find and select: `Uday1811/Face_Recognition`
5. Click "Connect"

### Step 3: Configure Service
Fill in these settings:

**Basic Settings:**
- Name: `face-recognition-app` (or your choice)
- Region: `Oregon` (or closest to you)
- Branch: `main`
- Root Directory: (leave empty)

**Build Settings:**
- Build Command: `pip install -r requirements_render.txt`
- Start Command: `python start_render.py`

**Plan:**
- Select: `Standard` ($25/month) - Required for RAM/CPU

**Environment Variables:**
Click "Add Environment Variable":
- Key: `PYTHON_VERSION`, Value: `3.11.0`

**Advanced:**
- Add Disk:
  - Name: `model-storage`
  - Mount Path: `/opt/render/project/.deepface`
  - Size: `2 GB`

Click "Create Web Service"

### Step 4: Create Database
1. Click "New +" → "PostgreSQL"
2. Name: `face-recognition-db`
3. Database: `deepface`
4. User: `postgres`
5. Region: Same as web service
6. Plan: `Starter` ($7/month)
7. Click "Create Database"

### Step 5: Connect Database
1. Go to your web service
2. Click "Environment"
3. Add variable:
   - Key: `DATABASE_URL`
   - Value: Copy from database "Internal Connection String"
4. Save changes (service will redeploy)

### Step 6: Setup Database Tables
1. Go to your database service
2. Click "Connect" → "External Connection"
3. Copy the connection details
4. Open pgAdmin or any PostgreSQL client
5. Connect using those details
6. Run these SQL files (in order):
   - `deepface-master/deepface-master/deepface-master/add_groups_support.sql`
   - `deepface-master/deepface-master/deepface-master/ADD_SPEED_INDEXES.sql`

### Step 7: Wait for Deployment
- Initial build: 10-15 minutes
- Model downloads: 5-10 minutes
- Total: ~20-25 minutes

Watch the logs to see progress.

### Step 8: Access Your App
Once deployed, you'll get a URL like:
```
https://face-recognition-app.onrender.com
```

## ⚠️ Important Notes

### Cost
- Web Service (Standard): $25/month
- PostgreSQL (Starter): $7/month
- Persistent Disk (2GB): $0.50/month
- **Total: ~$32.50/month**

### First Request
- May take 30-60 seconds (cold start)
- Models need to load into memory

### File Storage
- Uploaded photos are temporary
- For production, consider AWS S3 or Cloudinary

### Performance
- Slower than local deployment
- Group verification: 15-30 seconds (vs 8-12 local)

## 🔧 Troubleshooting

### Build Fails
- Check logs in Render dashboard
- Verify `requirements_render.txt` exists
- Ensure Python 3.11 is set

### Database Connection Error
- Verify `DATABASE_URL` is set correctly
- Check database is running
- Ensure SQL scripts were run

### App Crashes
- Check logs for errors
- Verify disk is mounted
- Ensure Standard plan (not Starter)

### Slow Performance
- First request is always slow (cold start)
- Subsequent requests should be faster
- Consider upgrading plan if needed

## 📚 Full Documentation

For detailed information, see:
- `RENDER_DEPLOYMENT.md` - Complete deployment guide
- `README.md` - Application documentation
- `SETUP_GUIDE.md` - Local setup instructions

## 🆘 Need Help?

1. Check Render logs: Dashboard → Your Service → Logs
2. Read: https://render.com/docs
3. GitHub Issues: https://github.com/Uday1811/Face_Recognition/issues

## 🎯 Alternative: Local Deployment

If Render costs are too high, you can run locally:

```bash
# Terminal 1
python run_api.py

# Terminal 2
cd deepface-master/deepface-master/deepface-master
python web_bank_system.py

# Open: http://localhost:5001
```

Local deployment is:
- ✅ Free
- ✅ Faster
- ✅ Full control
- ❌ Not accessible from internet
- ❌ Requires your computer to be on

## ✨ Success Checklist

After deployment, verify:
- [ ] Web service is running (green status)
- [ ] Database is connected
- [ ] Can access the URL
- [ ] Can register a customer
- [ ] Can create a group
- [ ] Can verify a group photo
- [ ] Face detection works
- [ ] Results are accurate

---

**Ready to deploy?** Follow the steps above and your app will be live in ~25 minutes! 🚀
