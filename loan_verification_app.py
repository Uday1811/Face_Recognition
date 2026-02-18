"""
Loan Eligibility Verification System
Desktop Application using Tkinter
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import requests
import base64
import io
import threading

class LoanVerificationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Loan Eligibility Verification System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1e3c72')
        
        # API Configuration
        self.API_URL = "http://localhost:5005"
        
        # Variables
        self.person_image_path = None
        self.group_image_path = None
        self.person_image = None
        self.group_image = None
        
        self.setup_ui()
        self.check_api_status()
    
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#1e3c72')
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="🏦 Loan Eligibility Verification System",
            font=("Arial", 32, "bold"),
            bg='#1e3c72',
            fg='white'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Verify person presence in group photo for loan eligibility",
            font=("Arial", 14),
            bg='#1e3c72',
            fg='#e0e0e0'
        )
        subtitle_label.pack()
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#1e3c72')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left Panel - Register Person
        self.create_left_panel(main_frame)
        
        # Right Panel - Verify in Group
        self.create_right_panel(main_frame)
        
        # Status Bar
        self.create_status_bar()

    
    def create_left_panel(self, parent):
        left_frame = tk.Frame(parent, bg='white', relief=tk.RAISED, borderwidth=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Header
        header = tk.Label(
            left_frame,
            text="👤 Register Person",
            font=("Arial", 24, "bold"),
            bg='white',
            fg='#1e3c72'
        )
        header.pack(pady=20)
        
        subtitle = tk.Label(
            left_frame,
            text="Upload person's photo to store in database",
            font=("Arial", 12),
            bg='white',
            fg='#666'
        )
        subtitle.pack()
        
        # Image display area
        self.person_image_label = tk.Label(
            left_frame,
            text="No image selected",
            bg='#f0f0f0',
            width=50,
            height=15,
            relief=tk.SUNKEN
        )
        self.person_image_label.pack(pady=20, padx=20)
        
        # Upload button
        upload_btn = tk.Button(
            left_frame,
            text="📁 Select Person Image",
            font=("Arial", 14, "bold"),
            bg='#2a5298',
            fg='white',
            command=self.select_person_image,
            cursor='hand2',
            padx=20,
            pady=10
        )
        upload_btn.pack(pady=10)
        
        # Store button
        self.store_btn = tk.Button(
            left_frame,
            text="💾 STORE IN DATABASE",
            font=("Arial", 16, "bold"),
            bg='#1e3c72',
            fg='white',
            command=self.store_person,
            cursor='hand2',
            padx=30,
            pady=15,
            state=tk.DISABLED
        )
        self.store_btn.pack(pady=20)
        
        # Result area
        self.left_result = tk.Label(
            left_frame,
            text="",
            font=("Arial", 12),
            bg='white',
            wraplength=400
        )
        self.left_result.pack(pady=10)

    
    def create_right_panel(self, parent):
        right_frame = tk.Frame(parent, bg='white', relief=tk.RAISED, borderwidth=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Header
        header = tk.Label(
            right_frame,
            text="👥 Verify in Group",
            font=("Arial", 24, "bold"),
            bg='white',
            fg='#1e3c72'
        )
        header.pack(pady=20)
        
        subtitle = tk.Label(
            right_frame,
            text="Upload group photo to check loan eligibility",
            font=("Arial", 12),
            bg='white',
            fg='#666'
        )
        subtitle.pack()
        
        # Image display area
        self.group_image_label = tk.Label(
            right_frame,
            text="No image selected",
            bg='#f0f0f0',
            width=50,
            height=15,
            relief=tk.SUNKEN
        )
        self.group_image_label.pack(pady=20, padx=20)
        
        # Upload button
        upload_btn = tk.Button(
            right_frame,
            text="📁 Select Group Photo",
            font=("Arial", 14, "bold"),
            bg='#2a5298',
            fg='white',
            command=self.select_group_image,
            cursor='hand2',
            padx=20,
            pady=10
        )
        upload_btn.pack(pady=10)
        
        # Verify button
        self.verify_btn = tk.Button(
            right_frame,
            text="🔍 VERIFY ELIGIBILITY",
            font=("Arial", 16, "bold"),
            bg='#1e3c72',
            fg='white',
            command=self.verify_eligibility,
            cursor='hand2',
            padx=30,
            pady=15,
            state=tk.DISABLED
        )
        self.verify_btn.pack(pady=20)
        
        # Result area
        self.right_result = tk.Label(
            right_frame,
            text="",
            font=("Arial", 12, "bold"),
            bg='white',
            wraplength=400
        )
        self.right_result.pack(pady=10)

    
    def create_status_bar(self):
        status_frame = tk.Frame(self.root, bg='white', relief=tk.SUNKEN, borderwidth=1)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="API Status: Checking...",
            font=("Arial", 10),
            bg='white',
            anchor=tk.W
        )
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.db_label = tk.Label(
            status_frame,
            text="Database: Connected",
            font=("Arial", 10),
            bg='white',
            anchor=tk.E
        )
        self.db_label.pack(side=tk.RIGHT, padx=10, pady=5)
    
    def check_api_status(self):
        def check():
            try:
                response = requests.get(self.API_URL, timeout=5)
                if response.ok:
                    self.status_label.config(text="✅ API Status: Online", fg='green')
                else:
                    self.status_label.config(text="❌ API Status: Error", fg='red')
            except:
                self.status_label.config(text="❌ API Status: Offline", fg='red')
                messagebox.showerror(
                    "API Error",
                    "Cannot connect to DeepFace API!\n\nPlease run: python run_api.py"
                )
        
        threading.Thread(target=check, daemon=True).start()
    
    def select_person_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Person Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png"), ("All files", "*.*")]
        )
        
        if file_path:
            self.person_image_path = file_path
            self.display_image(file_path, self.person_image_label)
            self.store_btn.config(state=tk.NORMAL)
            self.left_result.config(text="")

    
    def select_group_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Group Photo",
            filetypes=[("Image files", "*.jpg *.jpeg *.png"), ("All files", "*.*")]
        )
        
        if file_path:
            self.group_image_path = file_path
            self.display_image(file_path, self.group_image_label)
            self.verify_btn.config(state=tk.NORMAL)
            self.right_result.config(text="")
    
    def display_image(self, image_path, label):
        try:
            image = Image.open(image_path)
            image.thumbnail((400, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            label.config(image=photo, text="")
            label.image = photo
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def image_to_base64(self, image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def store_person(self):
        if not self.person_image_path:
            messagebox.showwarning("Warning", "Please select a person image first!")
            return
        
        self.store_btn.config(state=tk.DISABLED, text="⏳ Storing...")
        self.left_result.config(text="Processing...", fg='blue')
        
        def process():
            try:
                # Read image as base64
                with open(self.person_image_path, 'rb') as f:
                    img_data = base64.b64encode(f.read()).decode('utf-8')
                    img_base64 = f"data:image/jpeg;base64,{img_data}"
                
                # Get filename without extension
                import os
                person_name = os.path.splitext(os.path.basename(self.person_image_path))[0]
                
                # Register in database
                response = requests.post(
                    f"{self.API_URL}/register",
                    json={
                        "img": img_base64,
                        "img_name": person_name,
                        "model_name": "Facenet",
                        "detector_backend": "retinaface"
                    },
                    timeout=120
                )
                
                if response.ok:
                    self.root.after(0, lambda: self.show_store_success(person_name))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_store_error(error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_store_error(str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_store_success(self, person_name):
        self.store_btn.config(state=tk.NORMAL, text="💾 STORE IN DATABASE")
        self.left_result.config(
            text=f"✅ SUCCESS!\n\n{person_name} has been stored in database!",
            fg='green',
            font=("Arial", 14, "bold")
        )
        messagebox.showinfo(
            "Success",
            f"Person '{person_name}' has been successfully registered!\n\nYou can now verify them in group photos."
        )
    
    def show_store_error(self, error):
        self.store_btn.config(state=tk.NORMAL, text="💾 STORE IN DATABASE")
        self.left_result.config(
            text=f"❌ ERROR\n\n{error}",
            fg='red',
            font=("Arial", 12)
        )
        messagebox.showerror("Error", f"Failed to store person:\n\n{error}")
    
    def verify_eligibility(self):
        if not self.group_image_path:
            messagebox.showwarning("Warning", "Please select a group photo first!")
            return
        
        self.verify_btn.config(state=tk.DISABLED, text="⏳ Verifying...")
        self.right_result.config(text="Analyzing group photo...", fg='blue')
        
        def process():
            try:
                # Read image as base64
                with open(self.group_image_path, 'rb') as f:
                    img_data = base64.b64encode(f.read()).decode('utf-8')
                    img_base64 = f"data:image/jpeg;base64,{img_data}"
                
                # Search for faces in group photo
                response = requests.post(
                    f"{self.API_URL}/search",
                    json={
                        "img": img_base64,
                        "model_name": "Facenet",
                        "detector_backend": "retinaface",
                        "k": 10
                    },
                    timeout=180
                )
                
                if response.ok:
                    data = response.json()
                    matches = data.get('results', [])
                    verified_matches = [m for m in matches if m.get('verified', False)]
                    
                    self.root.after(0, lambda: self.show_verification_result(verified_matches))
                else:
                    error = response.json().get('error', 'Unknown error')
                    self.root.after(0, lambda: self.show_verification_error(error))
                    
            except Exception as e:
                self.root.after(0, lambda: self.show_verification_error(str(e)))
        
        threading.Thread(target=process, daemon=True).start()

    
    def show_verification_result(self, matches):
        self.verify_btn.config(state=tk.NORMAL, text="🔍 VERIFY ELIGIBILITY")
        
        if matches:
            # ELIGIBLE - Person found in group
            names = [m.get('img_name', 'Unknown') for m in matches]
            names_str = ', '.join(names)
            
            result_text = f"✅ ELIGIBLE FOR LOAN\n\n"
            result_text += f"Found {len(matches)} registered person(s):\n"
            result_text += f"{names_str}\n\n"
            result_text += "Person verified in group photo!"
            
            self.right_result.config(
                text=result_text,
                fg='green',
                font=("Arial", 14, "bold"),
                bg='#d4edda',
                padx=20,
                pady=20
            )
            
            # Show detailed result dialog
            details = "LOAN ELIGIBILITY: APPROVED ✅\n\n"
            details += f"Verified Persons: {len(matches)}\n\n"
            for i, match in enumerate(matches, 1):
                confidence = (1 - match.get('distance', 0)) * 100
                details += f"{i}. {match.get('img_name', 'Unknown')}\n"
                details += f"   Confidence: {confidence:.1f}%\n\n"
            
            messagebox.showinfo("✅ ELIGIBLE FOR LOAN", details)
            
        else:
            # NOT ELIGIBLE - Person not found
            result_text = "❌ NOT ELIGIBLE FOR LOAN\n\n"
            result_text += "No registered persons found\n"
            result_text += "in the group photo.\n\n"
            result_text += "Person not verified!"
            
            self.right_result.config(
                text=result_text,
                fg='red',
                font=("Arial", 14, "bold"),
                bg='#f8d7da',
                padx=20,
                pady=20
            )
            
            messagebox.showwarning(
                "❌ NOT ELIGIBLE",
                "No registered persons found in the group photo.\n\n"
                "The person is NOT ELIGIBLE for the loan."
            )
    
    def show_verification_error(self, error):
        self.verify_btn.config(state=tk.NORMAL, text="🔍 VERIFY ELIGIBILITY")
        self.right_result.config(
            text=f"❌ ERROR\n\n{error}",
            fg='red',
            font=("Arial", 12)
        )
        messagebox.showerror("Error", f"Verification failed:\n\n{error}")


def main():
    root = tk.Tk()
    app = LoanVerificationApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
