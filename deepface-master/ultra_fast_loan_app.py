"""
ULTRA FAST Loan Eligibility Verification System
Maximum speed optimization with progress tracking
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import requests
import base64
import threading
import os
import time

class UltraFastLoanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultra Fast Loan Eligibility System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0f2027')
        
        self.API_URL = "http://localhost:5005"
        
        # Store registered person data
        self.registered_person = None
        self.registered_image_path = None
        self.person_image_base64 = None
        
        self.group_image_path = None
        
        self.setup_ui()
        self.check_api()
    
    def setup_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="⚡ ULTRA FAST Loan System",
            font=("Arial", 38, "bold"),
            bg='#0f2027',
            fg='#00d4ff'
        )
        title.pack(pady=15)
        
        subtitle = tk.Label(
            self.root,
            text="Lightning Speed • Age Detection • Real-time Progress",
            font=("Arial", 14),
            bg='#0f2027',
            fg='#ffffff'
        )
        subtitle.pack()
        
        # Main container
        main = tk.Frame(self.root, bg='#0f2027')
        main.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Left panel
        self.create_register_panel(main)
        
        # Right panel
        self.create_verify_panel(main)
        
        # Status
        self.create_status()

    
    def create_register_panel(self, parent):
        frame = tk.Frame(parent, bg='white', relief=tk.RAISED, bd=3)
        frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(
            frame,
            text="👤 Register Person",
            font=("Arial", 28, "bold"),
            bg='white',
            fg='#0f2027'
        ).pack(pady=15)
        
        tk.Label(
            frame,
            text="Upload photo • Auto-detect age, gender, emotion",
            font=("Arial", 12),
            bg='white',
            fg='#666'
        ).pack()
        
        # Image display
        self.person_img_label = tk.Label(
            frame,
            text="No image selected",
            bg='#f5f5f5',
            width=55,
            height=18,
            relief=tk.SUNKEN,
            bd=2,
            compound='center'
        )
        self.person_img_label.pack(pady=15, padx=15)
        
        # Progress bar
        self.register_progress = ttk.Progressbar(
            frame,
            mode='indeterminate',
            length=450
        )
        self.register_progress.pack(pady=5)
        
        # Progress label
        self.register_progress_label = tk.Label(
            frame,
            text="",
            font=("Arial", 10),
            bg='white',
            fg='#0066cc'
        )
        self.register_progress_label.pack()
        
        # Buttons
        tk.Button(
            frame,
            text="📁 SELECT IMAGE",
            font=("Arial", 14, "bold"),
            bg='#0066cc',
            fg='white',
            command=self.select_person,
            cursor='hand2',
            padx=25,
            pady=12
        ).pack(pady=8)
        
        self.register_btn = tk.Button(
            frame,
            text="⚡ INSTANT REGISTER",
            font=("Arial", 16, "bold"),
            bg='#00d4ff',
            fg='#0f2027',
            command=self.ultra_fast_register,
            cursor='hand2',
            padx=35,
            pady=15,
            state=tk.DISABLED
        )
        self.register_btn.pack(pady=10)
        
        # Result
        self.register_result = tk.Label(
            frame,
            text="",
            font=("Arial", 11, "bold"),
            bg='white',
            wraplength=450,
            justify=tk.LEFT
        )
        self.register_result.pack(pady=10, padx=15)

    
    def create_verify_panel(self, parent):
        frame = tk.Frame(parent, bg='white', relief=tk.RAISED, bd=3)
        frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        tk.Label(
            frame,
            text="👥 Verify Eligibility",
            font=("Arial", 28, "bold"),
            bg='white',
            fg='#0f2027'
        ).pack(pady=15)
        
        tk.Label(
            frame,
            text="Upload group photo • Instant verification",
            font=("Arial", 12),
            bg='white',
            fg='#666'
        ).pack()
        
        # Image display
        self.group_img_label = tk.Label(
            frame,
            text="No image selected",
            bg='#f5f5f5',
            width=55,
            height=18,
            relief=tk.SUNKEN,
            bd=2,
            compound='center'
        )
        self.group_img_label.pack(pady=15, padx=15)
        
        # Progress bar
        self.verify_progress = ttk.Progressbar(
            frame,
            mode='indeterminate',
            length=450
        )
        self.verify_progress.pack(pady=5)
        
        # Progress label
        self.verify_progress_label = tk.Label(
            frame,
            text="",
            font=("Arial", 10),
            bg='white',
            fg='#0066cc'
        )
        self.verify_progress_label.pack()
        
        # Buttons
        tk.Button(
            frame,
            text="📁 SELECT GROUP PHOTO",
            font=("Arial", 14, "bold"),
            bg='#0066cc',
            fg='white',
            command=self.select_group,
            cursor='hand2',
            padx=25,
            pady=12
        ).pack(pady=8)
        
        self.verify_btn = tk.Button(
            frame,
            text="⚡ INSTANT VERIFY",
            font=("Arial", 16, "bold"),
            bg='#00d4ff',
            fg='#0f2027',
            command=self.ultra_fast_verify,
            cursor='hand2',
            padx=35,
            pady=15,
            state=tk.DISABLED
        )
        self.verify_btn.pack(pady=10)
        
        # Result
        self.verify_result = tk.Label(
            frame,
            text="",
            font=("Arial", 12, "bold"),
            bg='white',
            wraplength=450,
            justify=tk.CENTER
        )
        self.verify_result.pack(pady=10, padx=15)

    
    def create_status(self):
        status = tk.Frame(self.root, bg='white', relief=tk.SUNKEN, bd=1)
        status.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = tk.Label(
            status,
            text="⏳ Checking API...",
            font=("Arial", 11),
            bg='white',
            anchor=tk.W
        )
        self.status_label.pack(side=tk.LEFT, padx=15, pady=8)
        
        tk.Label(
            status,
            text="⚡ ULTRA FAST: ArcFace + MTCNN + Optimized",
            font=("Arial", 11, "bold"),
            bg='white',
            fg='#00d4ff',
            anchor=tk.E
        ).pack(side=tk.RIGHT, padx=15, pady=8)
    
    def check_api(self):
        def check():
            try:
                r = requests.get(self.API_URL, timeout=3)
                if r.ok:
                    self.status_label.config(text="✅ API Online - Ultra Fast Mode Ready", fg='green')
                else:
                    self.status_label.config(text="❌ API Error", fg='red')
            except:
                self.status_label.config(text="❌ API Offline - Run: python run_api.py", fg='red')
        
        threading.Thread(target=check, daemon=True).start()
    
    def select_person(self):
        path = filedialog.askopenfilename(
            title="Select Person Image",
            filetypes=[("Images", "*.jpg *.jpeg *.png")]
        )
        if path:
            self.registered_image_path = path
            self.display_img(path, self.person_img_label)
            self.register_btn.config(state=tk.NORMAL)
            self.register_result.config(text="")
            self.register_progress_label.config(text="")
    
    def select_group(self):
        path = filedialog.askopenfilename(
            title="Select Group Photo",
            filetypes=[("Images", "*.jpg *.jpeg *.png")]
        )
        if path:
            self.group_image_path = path
            self.display_img(path, self.group_img_label)
            if self.registered_person:
                self.verify_btn.config(state=tk.NORMAL)
            self.verify_result.config(text="")
            self.verify_progress_label.config(text="")

    
    def display_img(self, path, label):
        try:
            img = Image.open(path)
            # Resize to fit the label better
            img.thumbnail((450, 350), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            label.config(image=photo, text="", bg='#f5f5f5')
            label.image = photo  # Keep a reference to prevent garbage collection
        except Exception as e:
            label.config(text=f"Error loading image:\n{str(e)}", fg='red')
            print(f"Image display error: {e}")
    
    def img_to_base64(self, path):
        with open(path, 'rb') as f:
            return f"data:image/jpeg;base64,{base64.b64encode(f.read()).decode()}"
    
    def update_progress(self, progress_bar, label, text):
        self.root.after(0, lambda: label.config(text=text))
    
    def ultra_fast_register(self):
        if not self.registered_image_path:
            return
        
        self.register_btn.config(state=tk.DISABLED, text="⏳ Processing...")
        self.register_result.config(text="", bg='white')
        self.register_progress.start(10)
        
        def process():
            try:
                start_time = time.time()
                
                # Step 1: Load image
                self.update_progress(self.register_progress, self.register_progress_label, 
                                   "⚡ Loading image...")
                img_b64 = self.img_to_base64(self.registered_image_path)
                self.person_image_base64 = img_b64
                
                # Step 2: Analyze
                self.update_progress(self.register_progress, self.register_progress_label, 
                                   "⚡ Analyzing face (age, gender, emotion)...")
                
                response = requests.post(
                    f"{self.API_URL}/analyze",
                    json={
                        "img": img_b64,
                        "actions": ["age", "gender", "emotion"],
                        "detector_backend": "mtcnn",
                        "enforce_detection": True
                    },
                    timeout=60
                )
                
                if response.ok:
                    data = response.json()
                    if data.get('results'):
                        person_data = data['results'][0]
                        age = person_data.get('age', 'Unknown')
                        gender = person_data.get('dominant_gender', 'Unknown')
                        emotion = person_data.get('dominant_emotion', 'Unknown')
                        
                        # Store person data
                        name = os.path.splitext(os.path.basename(self.registered_image_path))[0]
                        self.registered_person = {
                            'name': name,
                            'age': age,
                            'gender': gender,
                            'emotion': emotion,
                            'image': img_b64
                        }
                        
                        elapsed = time.time() - start_time
                        
                        result = f"✅ REGISTERED IN {elapsed:.1f}s!\n\n"
                        result += f"📝 Name: {name}\n"
                        result += f"🎂 Age: {age} years\n"
                        result += f"👤 Gender: {gender}\n"
                        result += f"😊 Emotion: {emotion}\n\n"
                        result += "✓ Ready for instant verification!"
                        
                        self.root.after(0, lambda: self.show_register_success(result))
                    else:
                        self.root.after(0, lambda: self.show_error("register", "No face detected in image"))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_error("register", error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_error("register", str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_register_success(self, result):
        self.register_progress.stop()
        self.register_progress_label.config(text="✅ Complete!")
        self.register_btn.config(state=tk.NORMAL, text="⚡ INSTANT REGISTER")
        self.register_result.config(text=result, fg='green', bg='#d4edda', padx=10, pady=10)
        if self.group_image_path:
            self.verify_btn.config(state=tk.NORMAL)
    
    def show_error(self, panel, error):
        if panel == "register":
            self.register_progress.stop()
            self.register_progress_label.config(text="❌ Failed")
            self.register_btn.config(state=tk.NORMAL, text="⚡ INSTANT REGISTER")
            self.register_result.config(text=f"❌ Error: {error}", fg='red', bg='#f8d7da', padx=10, pady=10)
        else:
            self.verify_progress.stop()
            self.verify_progress_label.config(text="❌ Failed")
            self.verify_btn.config(state=tk.NORMAL, text="⚡ INSTANT VERIFY")
            self.verify_result.config(text=f"❌ Error: {error}", fg='red', bg='#f8d7da', padx=10, pady=10)
    
    def ultra_fast_verify(self):
        if not self.registered_person or not self.group_image_path:
            messagebox.showwarning("Warning", "Please register person first!")
            return
        
        self.verify_btn.config(state=tk.DISABLED, text="⏳ Verifying...")
        self.verify_result.config(text="", bg='white')
        self.verify_progress.start(10)
        
        def process():
            try:
                start_time = time.time()
                
                # Step 1: Load group image
                self.update_progress(self.verify_progress, self.verify_progress_label, 
                                   "⚡ Loading group photo...")
                group_b64 = self.img_to_base64(self.group_image_path)
                
                # Step 2: Compare faces
                self.update_progress(self.verify_progress, self.verify_progress_label, 
                                   "⚡ Comparing faces (ultra fast)...")
                
                response = requests.post(
                    f"{self.API_URL}/verify",
                    json={
                        "img1": self.person_image_base64,
                        "img2": group_b64,
                        "model_name": "ArcFace",
                        "detector_backend": "mtcnn",
                        "enforce_detection": False
                    },
                    timeout=90
                )
                
                if response.ok:
                    data = response.json()
                    verified = data.get('verified', False)
                    distance = data.get('distance', 1.0)
                    confidence = (1 - distance) * 100
                    
                    elapsed = time.time() - start_time
                    person = self.registered_person
                    
                    if verified:
                        result = f"🎉 ELIGIBLE FOR LOAN\n"
                        result += f"⚡ Verified in {elapsed:.1f}s\n\n"
                        result += f"✅ Person Found in Group!\n\n"
                        result += f"📝 Name: {person['name']}\n"
                        result += f"🎂 Age: {person['age']} years\n"
                        result += f"👤 Gender: {person['gender']}\n"
                        result += f"🎯 Match: {confidence:.1f}%\n\n"
                        result += "✓ LOAN APPROVED"
                        
                        self.root.after(0, lambda: self.show_eligible(result))
                    else:
                        result = f"❌ NOT ELIGIBLE\n"
                        result += f"⚡ Checked in {elapsed:.1f}s\n\n"
                        result += "Person NOT found in group\n\n"
                        result += f"📝 Registered: {person['name']}\n"
                        result += f"🎂 Age: {person['age']} years\n\n"
                        result += "✗ LOAN REJECTED"
                        
                        self.root.after(0, lambda: self.show_not_eligible(result))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_error("verify", error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_error("verify", str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_eligible(self, result):
        self.verify_progress.stop()
        self.verify_progress_label.config(text="✅ Verification Complete!")
        self.verify_btn.config(state=tk.NORMAL, text="⚡ INSTANT VERIFY")
        self.verify_result.config(
            text=result,
            fg='white',
            bg='#28a745',
            font=("Arial", 13, "bold"),
            padx=15,
            pady=15
        )
    
    def show_not_eligible(self, result):
        self.verify_progress.stop()
        self.verify_progress_label.config(text="✅ Verification Complete!")
        self.verify_btn.config(state=tk.NORMAL, text="⚡ INSTANT VERIFY")
        self.verify_result.config(
            text=result,
            fg='white',
            bg='#dc3545',
            font=("Arial", 13, "bold"),
            padx=15,
            pady=15
        )


def main():
    root = tk.Tk()
    app = UltraFastLoanApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
