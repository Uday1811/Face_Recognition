# 🏦 Loan Eligibility Verification System - User Guide

## 📱 Desktop Application

A professional desktop application for verifying loan eligibility by checking if a person appears in a group photo.

---

## 🚀 Quick Start

### Step 1: Install Requirements
```bash
pip install Pillow requests
```

### Step 2: Start API Server
```bash
python run_api.py
```

### Step 3: Run Application
**Option A: Double-click**
```
run_loan_app.bat
```

**Option B: Command line**
```bash
python loan_verification_app.py
```

---

## 📖 How to Use

### Left Panel - Register Person

1. **Click "📁 Select Person Image"**
   - Choose the person's photo
   - Image preview appears

2. **Click "💾 STORE IN DATABASE"**
   - Person is registered in database
   - Success message appears

### Right Panel - Verify Eligibility

1. **Click "📁 Select Group Photo"**
   - Choose a group photo
   - Image preview appears

2. **Click "🔍 VERIFY ELIGIBILITY"**
   - System analyzes the group photo
   - Result appears:
     - ✅ **ELIGIBLE** - Person found in group
     - ❌ **NOT ELIGIBLE** - Person not found

---

## 🎯 Use Case Example

### Scenario: Verify John for Loan

**Step 1: Register John**
1. Open application
2. Select John's photo (left panel)
3. Click "Store in Database"
4. ✅ John registered!

**Step 2: Verify in Group**
1. Upload group photo (right panel)
2. Click "Verify Eligibility"
3. Results:
   - If John is in photo: ✅ **ELIGIBLE FOR LOAN**
   - If John not in photo: ❌ **NOT ELIGIBLE**

---

## ✨ Features

- ✅ **Desktop Application** - No browser needed
- ✅ **Image Preview** - See images before processing
- ✅ **RetinaFace Detector** - Best accuracy for face detection
- ✅ **Facenet Model** - High accuracy face recognition
- ✅ **Real-time Status** - API and database status
- ✅ **Clear Results** - Eligible or Not Eligible
- ✅ **Professional UI** - Clean and easy to use
- ✅ **Threading** - Non-blocking operations

---

## 🔧 Technical Details

### Face Detection
- **Model:** RetinaFace (Best accuracy)
- **Purpose:** Detect faces in photos accurately

### Face Recognition
- **Model:** Facenet
- **Purpose:** Compare and match faces

### Database
- **Type:** PostgreSQL
- **Storage:** Face embeddings

---

## 📊 How It Works

### Registration Process:
1. User uploads person's photo
2. System detects face using RetinaFace
3. Extracts face embedding using Facenet
4. Stores in PostgreSQL database

### Verification Process:
1. User uploads group photo
2. System detects all faces in group
3. Compares each face with database
4. If match found → **ELIGIBLE**
5. If no match → **NOT ELIGIBLE**

---

## ⚠️ Requirements

### System Requirements:
- Windows 10/11
- Python 3.7+
- 4GB RAM minimum
- Internet connection (for API)

### Software Requirements:
- DeepFace API running (port 5005)
- PostgreSQL database connected
- Python packages: Pillow, requests

---

## 🐛 Troubleshooting

### "Cannot connect to API"
**Solution:**
```bash
python run_api.py
```

### "Failed to store person"
**Possible causes:**
- No face detected in photo
- Poor image quality
- API not running

**Solution:**
- Use clear photos with visible faces
- Check API is running
- Try different photo

### "Verification failed"
**Possible causes:**
- No faces in group photo
- Poor image quality
- API timeout

**Solution:**
- Use clear group photos
- Ensure faces are visible
- Wait for processing to complete

---

## 💡 Tips for Best Results

1. **Use High-Quality Photos**
   - Clear, well-lit images
   - Face clearly visible
   - Good resolution

2. **Face Position**
   - Face should be frontal
   - Not too far from camera
   - Not obscured

3. **Group Photos**
   - All faces should be visible
   - Good lighting
   - Not too crowded

4. **Multiple Registrations**
   - Register multiple photos of same person
   - Different angles
   - Better accuracy

---

## 📁 File Structure

```
deepface-master/
├── loan_verification_app.py    # Main application
├── run_loan_app.bat            # Windows launcher
├── app_requirements.txt        # Python dependencies
├── run_api.py                  # API server
└── LOAN_APP_GUIDE.md          # This guide
```

---

## 🎨 Application Features

### Left Panel (Register Person):
- Image upload button
- Image preview
- Store button
- Success/error messages

### Right Panel (Verify Eligibility):
- Image upload button
- Image preview
- Verify button
- Eligibility result

### Status Bar:
- API connection status
- Database connection status

---

## 🔐 Security Features

- Face embeddings stored (not actual photos)
- Secure database storage
- Local processing
- No data sent to external servers

---

## 📞 Support

### Check System Status:
```bash
python status.py
```

### Check Database:
```bash
python check_db_status.py
```

### View Logs:
- Check API server terminal for logs
- Application shows error messages

---

## 🎯 Summary

**Simple 2-Step Process:**

1. **Register Person** → Store in database
2. **Upload Group Photo** → Check eligibility

**Result:**
- ✅ Person in group = **ELIGIBLE FOR LOAN**
- ❌ Person not in group = **NOT ELIGIBLE**

---

## 🚀 Ready to Use!

1. Start API: `python run_api.py`
2. Run App: `python loan_verification_app.py`
3. Register person
4. Verify in group
5. Get result!

**That's it! Simple and effective loan eligibility verification!** 🎉
