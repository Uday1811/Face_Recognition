# Render Deployment Guide

## Important Considerations

⚠️ **Before deploying to Render, please note:**

1. **Cost**: Render's free tier has limitations. For this app you'll need:
   - Standard plan ($25/month) - for sufficient RAM/CPU
   - PostgreSQL database ($7/month for starter)
   - Persistent disk for models ($0.25/GB/month)

2. **Model Downloads**: First startup takes 5-10 minutes to download AI models (ArcFace, RetinaFace)

3. **File Storage**: Uploaded photos are stored temporarily. For production, use:
   - AWS S3
   - Cloudinary
   - Render Persistent Disk (limited)

4. **Performance**: Cloud deployment is slower than local due to:
   - Network latency
   - Shared resources
   - Cold starts

## Deployment Steps

### Option 1: Deploy via Render Dashboard (Recommended)

1. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub

2. **Connect GitHub Repository**
   - Click "New +"
   - Select "Blueprint"
   - Connect your GitHub account
   - Select repository: `Uday1811/Face_Recognition`

3. **Configure Blueprint**
   - Render will detect `render.yaml`
   - Review services:
     - PostgreSQL database
     - Web service
   - Click "Apply"

4. **Set Environment Variables**
   - `PYTHON_VERSION`: 3.11.0
   - `DATABASE_URL`: (auto-configured from database)
   - `PORT`: 10000 (auto-configured)

5. **Wait for Deployment**
   - Initial build: 10-15 minutes
   - Model download: 5-10 minutes
   - Total: ~20-25 minutes

6. **Setup Database**
   - Go to your database service
   - Click "Connect" → "External Connection"
   - Copy connection string
   - Use pgAdmin or psql to run:
     - `add_groups_support.sql`
     - `ADD_SPEED_INDEXES.sql`

7. **Access Your App**
   - URL: `https://face-recognition-app.onrender.com`
   - First request may be slow (cold start)

### Option 2: Deploy via Render CLI

```bash
# Install Render CLI
npm install -g @render/cli

# Login
render login

# Deploy
render blueprint launch
```

### Option 3: Manual Deployment

1. **Create PostgreSQL Database**
   - New → PostgreSQL
   - Name: `face-recognition-db`
   - Plan: Starter ($7/month)
   - Region: Oregon

2. **Create Web Service**
   - New → Web Service
   - Connect GitHub repo
   - Name: `face-recognition-app`
   - Environment: Python 3
   - Build Command: `pip install -r requirements_render.txt`
   - Start Command: `python start_render.py`
   - Plan: Standard ($25/month)
   - Add Disk:
     - Name: model-storage
     - Mount Path: `/opt/render/project/.deepface`
     - Size: 2GB

3. **Environment Variables**
   - Add `DATABASE_URL` from database connection string

## Post-Deployment

### Test the Application

```bash
# Check if API is running
curl https://your-app.onrender.com/api/status

# Should return: {"api": true, "database": true}
```

### Monitor Logs

```bash
# Via Dashboard
- Go to your service
- Click "Logs" tab

# Via CLI
render logs -f face-recognition-app
```

## Limitations on Render

1. **Free Tier**: Not suitable for this app (insufficient RAM)
2. **Cold Starts**: App sleeps after 15 min inactivity (paid plans only)
3. **Build Time**: 10-15 minutes on each deploy
4. **File Storage**: Ephemeral (use persistent disk or S3)
5. **Timeout**: 300 seconds max request time

## Cost Estimate

Monthly costs:
- Web Service (Standard): $25
- PostgreSQL (Starter): $7
- Persistent Disk (2GB): $0.50
- **Total: ~$32.50/month**

## Alternative: Deploy Locally

For development/testing, local deployment is recommended:

```bash
# Terminal 1
python run_api.py

# Terminal 2
cd deepface-master/deepface-master/deepface-master
python web_bank_system.py

# Open: http://localhost:5001
```

## Production Recommendations

For production deployment, consider:

1. **AWS EC2** or **DigitalOcean Droplet**
   - More control
   - Better performance
   - Lower cost for 24/7 operation

2. **Docker Deployment**
   - Use provided `docker-compose.yml`
   - Deploy to any cloud provider

3. **Separate Services**
   - API on one server
   - Web app on another
   - Database on managed service

## Troubleshooting

### Build Fails
- Check `requirements_render.txt`
- Ensure Python 3.11 is specified
- Check build logs for errors

### Database Connection Error
- Verify `DATABASE_URL` environment variable
- Check database is running
- Run SQL setup scripts

### Models Not Loading
- Check persistent disk is mounted
- Verify disk has 2GB space
- Check logs for download errors

### Slow Performance
- Upgrade to higher plan
- Add more workers in `start_render.py`
- Optimize image sizes

## Support

For deployment issues:
- Render Docs: https://render.com/docs
- GitHub Issues: https://github.com/Uday1811/Face_Recognition/issues

## Security Notes

⚠️ **Important for Production:**

1. Change default database password
2. Add authentication to web app
3. Use HTTPS only
4. Implement rate limiting
5. Add CORS protection
6. Sanitize file uploads
7. Use environment variables for secrets

## Next Steps

After successful deployment:

1. Test customer registration
2. Create test groups
3. Upload test photos
4. Verify face detection works
5. Check database connectivity
6. Monitor performance
7. Set up backups

---

**Note**: This is a resource-intensive application. Local deployment is recommended for development and testing. Cloud deployment is best for production with proper infrastructure.
