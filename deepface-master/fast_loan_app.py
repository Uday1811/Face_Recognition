"""
FAST Loan Eligibility Verification System
Optimized for speed with age detection
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import requests
import base64
import threading
import os

class FastLoanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fast Loan Eligibility System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1e3c72')
        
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
            text="⚡ FAST Loan Eligibility System",
            font=("Arial", 36, "bold"),
            bg='#1e3c72',
            fg='white'
        )
        title.pack(pady=15)
        
        subtitle = tk.Label(
            self.root,
            text="Quick verification with age detection • Optimized for speed",
            font=("Arial", 14),
            bg='#1e3c72',
            fg='#e0e0e0'
        )
        subtitle.pack()
        
        # Main container
        main = tk.Frame(self.root, bg='#1e3c72')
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
            fg='#1e3c72'
        ).pack(pady=15)
        
        tk.Label(
            frame,
            text="Upload person's photo (will analyze age)",
            font=("Arial", 13),
            bg='white',
            fg='#666'
        ).pack()
        
        # Image display
        self.person_img_label = tk.Label(
            frame,
            text="No image",
            bg='#f5f5f5',
            width=55,
            height=18,
            relief=tk.SUNKEN,
            bd=2
        )
        self.person_img_label.pack(pady=15, padx=15)
        
        # Buttons
        tk.Button(
            frame,
            text="📁 SELECT IMAGE",
            font=("Arial", 14, "bold"),
            bg='#2a5298',
            fg='white',
            command=self.select_person,
            cursor='hand2',
            padx=25,
            pady=12
        ).pack(pady=8)
        
        self.register_btn = tk.Button(
            frame,
            text="⚡ QUICK REGISTER",
            font=("Arial", 16, "bold"),
            bg='#1e3c72',
            fg='white',
            command=self.quick_register,
            cursor='hand2',
            padx=35,
            pady=15,
            state=tk.DISABLED
        )
        self.register_btn.pack(pady=15)
        
        # Result
        self.register_result = tk.Label(
            frame,
            text="",
            font=("Arial", 12, "bold"),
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
            fg='#1e3c72'
        ).pack(pady=15)
        
        tk.Label(
            frame,
            text="Upload group photo for fast verification",
            font=("Arial", 13),
            bg='white',
            fg='#666'
        ).pack()
        
        # Image display
        self.group_img_label = tk.Label(
            frame,
            text="No image",
            bg='#f5f5f5',
            width=55,
            height=18,
            relief=tk.SUNKEN,
            bd=2
        )
        self.group_img_label.pack(pady=15, padx=15)
        
        # Buttons
        tk.Button(
            frame,
            text="📁 SELECT GROUP PHOTO",
            font=("Arial", 14, "bold"),
            bg='#2a5298',
            fg='white',
            command=self.select_group,
            cursor='hand2',
            padx=25,
            pady=12
        ).pack(pady=8)
        
        self.verify_btn = tk.Button(
            frame,
            text="⚡ FAST VERIFY",
            font=("Arial", 16, "bold"),
            bg='#1e3c72',
            fg='white',
            command=self.fast_verify,
            cursor='hand2',
            padx=35,
            pady=15,
            state=tk.DISABLED
        )
        self.verify_btn.pack(pady=15)
        
        # Result
        self.verify_result = tk.Label(
            frame,
            text="",
            font=("Arial", 13, "bold"),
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
            text="⚡ Optimized: ArcFace + MTCNN",
            font=("Arial", 11, "bold"),
            bg='white',
            fg='#1e3c72',
            anchor=tk.E
        ).pack(side=tk.RIGHT, padx=15, pady=8)
    
    def check_api(self):
        def check():
            try:
                r = requests.get(self.API_URL, timeout=3)
                if r.ok:
                    self.status_label.config(text="✅ API Online - Ready", fg='green')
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

    
    def display_img(self, path, label):
        try:
            img = Image.open(path)
            img.thumbnail((450, 350), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            label.config(image=photo, text="")
            label.image = photo
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load: {e}")
    
    def img_to_base64(self, path):
        with open(path, 'rb') as f:
            return f"data:image/jpeg;base64,{base64.b64encode(f.read()).decode()}"
    
    def quick_register(self):
        if not self.registered_image_path:
            return
        
        self.register_btn.config(state=tk.DISABLED, text="⏳ Processing...")
        self.register_result.config(text="Analyzing person...", fg='blue')
        
        def process():
            try:
                # Convert to base64
                img_b64 = self.img_to_base64(self.registered_image_path)
                self.person_image_base64 = img_b64
                
                # Analyze person (get age, gender, etc.)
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
                        
                        result = f"✅ REGISTERED!\n\n"
                        result += f"Name: {name}\n"
                        result += f"Age: {age} years\n"
                        result += f"Gender: {gender}\n"
                        result += f"Emotion: {emotion}\n\n"
                        result += "Ready for verification!"
                        
                        self.root.after(0, lambda: self.show_register_success(result))
                    else:
                        self.root.after(0, lambda: self.show_error("register", "No face detected"))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_error("register", error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_error("register", str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_register_success(self, result):
        self.register_btn.config(state=tk.NORMAL, text="⚡ QUICK REGISTER")
        self.register_result.config(text=result, fg='green', bg='#d4edda', padx=10, pady=10)
        if self.group_image_path:
            self.verify_btn.config(state=tk.NORMAL)
    
    def show_error(self, panel, error):
        if panel == "register":
            self.register_btn.config(state=tk.NORMAL, text="⚡ QUICK REGISTER")
            self.register_result.config(text=f"❌ Error: {error}", fg='red')
        else:
            self.verify_btn.config(state=tk.NORMAL, text="⚡ FAST VERIFY")
            self.verify_result.config(text=f"❌ Error: {error}", fg='red')
    
    def fast_verify(self):
        if not self.registered_person or not self.group_image_path:
            messagebox.showwarning("Warning", "Please register person first!")
            return
        
        self.verify_btn.config(state=tk.DISABLED, text="⏳ Verifying...")
        self.verify_result.config(text="⚡ Fast verification in progress...", fg='blue', bg='white')
        
        def process():
            try:
                # Convert group image
                group_b64 = self.img_to_base64(self.group_image_path)
                
                # Direct verification using verify endpoint (faster than search)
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
                    
                    person = self.registered_person
                    
                    if verified:
                        result = "🎉 ELIGIBLE FOR LOAN\n\n"
                        result += f"✅ Person Found in Group!\n\n"
                        result += f"Name: {person['name']}\n"
                        result += f"Age: {person['age']} years\n"
                        result += f"Gender: {person['gender']}\n"
                        result += f"Match Confidence: {confidence:.1f}%\n\n"
                        result += "LOAN APPROVED ✓"
                        
                        self.root.after(0, lambda: self.show_eligible(result))
                    else:
                        result = "❌ NOT ELIGIBLE\n\n"
                        result += "Person NOT found in group photo\n\n"
                        result += f"Registered: {person['name']}\n"
                        result += f"Age: {person['age']} years\n\n"
                        result += "LOAN REJECTED ✗"
                        
                        self.root.after(0, lambda: self.show_not_eligible(result))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_error("verify", error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_error("verify", str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_eligible(self, result):
        self.verify_btn.config(state=tk.NORMAL, text="⚡ FAST VERIFY")
        self.verify_result.config(
            text=result,
            fg='white',
            bg='#28a745',
            font=("Arial", 14, "bold"),
            padx=15,
            pady=15
        )
        messagebox.showinfo("✅ ELIGIBLE", result)
    
    def show_not_eligible(self, result):
        self.verify_btn.config(state=tk.NORMAL, text="⚡ FAST VERIFY")
        self.verify_result.config(
            text=result,
            fg='white',
            bg='#dc3545',
            font=("Arial", 14, "bold"),
            padx=15,
            pady=15
        )
        messagebox.showwarning("❌ NOT ELIGIBLE", result)


def main():
    root = tk.Tk()
    app = FastLoanApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
