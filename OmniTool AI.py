# Old version , without background remover
# import customtkinter as ctk
# from tkinter import filedialog, messagebox
# import qrcode
# from PIL import Image, ImageFilter, ImageOps
# import os
# import threading
# import time

# # --- CONFIGURATION ---
# ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
# ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

# class OmniToolApp(ctk.CTk):
#     def __init__(self):
#         super().__init__()

#         # Window Setup
#         self.title("OmniTool Pro v1.0")
#         self.geometry("900x600")
#         self.grid_columnconfigure(1, weight=1)
#         self.grid_rowconfigure(0, weight=1)

#         # Assets & State
#         self.current_image = None
#         self.original_image = None
        
#         # --- UI LAYOUT ---
#         self.create_sidebar()
#         self.create_frames()
#         self.show_frame("home")

#     def create_sidebar(self):
#         """Creates the navigation sidebar on the left."""
#         self.sidebar_frame = ctk.CTkFrame(self, width=140, corner_radius=0)
#         self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
#         self.sidebar_frame.grid_rowconfigure(4, weight=1)

#         # Logo / Title
#         self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="OMNI\nTOOL", font=ctk.CTkFont(size=20, weight="bold"))
#         self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

#         # Navigation Buttons
#         self.btn_home = ctk.CTkButton(self.sidebar_frame, text="Home", command=lambda: self.show_frame("home"))
#         self.btn_home.grid(row=1, column=0, padx=20, pady=10)

#         self.btn_qr = ctk.CTkButton(self.sidebar_frame, text="QR Studio", command=lambda: self.show_frame("qr"))
#         self.btn_qr.grid(row=2, column=0, padx=20, pady=10)

#         self.btn_img = ctk.CTkButton(self.sidebar_frame, text="Image Lab", command=lambda: self.show_frame("img"))
#         self.btn_img.grid(row=3, column=0, padx=20, pady=10)

#         # Footer
#         self.label_version = ctk.CTkLabel(self.sidebar_frame, text="v1.0.0", text_color="gray")
#         self.label_version.grid(row=5, column=0, padx=20, pady=20)

#     def create_frames(self):
#         """Initializes the different screens (Frames)."""
#         # 1. HOME FRAME
#         self.home_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        
#         lbl_welcome = ctk.CTkLabel(self.home_frame, text="Welcome to OmniTool", font=ctk.CTkFont(size=40, weight="bold"))
#         lbl_welcome.pack(pady=(150, 20))
        
#         lbl_desc = ctk.CTkLabel(self.home_frame, text="Select a tool from the sidebar to begin.\n\n• Generate High-Res QR Codes\n• Process and Filter Images", font=ctk.CTkFont(size=16))
#         lbl_desc.pack(pady=10)

#         # 2. QR STUDIO FRAME
#         self.qr_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
#         self.qr_frame.grid_columnconfigure(0, weight=1)

#         # QR Input Area
#         self.qr_input = ctk.CTkEntry(self.qr_frame, placeholder_text="Enter URL or Text here...", width=400)
#         self.qr_input.grid(row=0, column=0, pady=(40, 20), sticky="n")

#         self.btn_gen_qr = ctk.CTkButton(self.qr_frame, text="Generate QR", command=self.generate_qr, fg_color="#2CC985", hover_color="#229A65")
#         self.btn_gen_qr.grid(row=1, column=0, pady=10)

#         # QR Preview Area
#         self.qr_preview_frame = ctk.CTkFrame(self.qr_frame, width=250, height=250)
#         self.qr_preview_frame.grid(row=2, column=0, pady=20)
#         self.qr_label = ctk.CTkLabel(self.qr_preview_frame, text="QR Preview")
#         self.qr_label.place(relx=0.5, rely=0.5, anchor="center")

#         self.btn_save_qr = ctk.CTkButton(self.qr_frame, text="Save QR Image", command=self.save_qr, state="disabled")
#         self.btn_save_qr.grid(row=3, column=0, pady=20)

#         # 3. IMAGE LAB FRAME
#         self.img_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
#         self.img_frame.grid_columnconfigure((0, 1), weight=1)

#         # Controls
#         self.btn_upload = ctk.CTkButton(self.img_frame, text="Upload Image", command=self.upload_image)
#         self.btn_upload.grid(row=0, column=0, columnspan=2, pady=(20, 10))

#         # Filters
#         self.filter_option = ctk.CTkOptionMenu(self.img_frame, values=["Original", "Grayscale", "Blur", "Contour", "Invert"])
#         self.filter_option.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        
#         self.btn_apply = ctk.CTkButton(self.img_frame, text="Apply Filter", command=self.apply_filter, fg_color="#E59400", hover_color="#B87700")
#         self.btn_apply.grid(row=1, column=1, padx=10, pady=10, sticky="w")

#         # Image Viewer
#         self.img_preview_lbl = ctk.CTkLabel(self.img_frame, text="No Image Loaded", width=400, height=300, fg_color="#2b2b2b", corner_radius=10)
#         self.img_preview_lbl.grid(row=2, column=0, columnspan=2, pady=20, padx=20)

#         self.btn_save_img = ctk.CTkButton(self.img_frame, text="Save Result", command=self.save_image, state="disabled")
#         self.btn_save_img.grid(row=3, column=0, columnspan=2, pady=10)

#     def show_frame(self, name):
#         """Switches between visible frames."""
#         # Hide all
#         self.home_frame.grid_forget()
#         self.qr_frame.grid_forget()
#         self.img_frame.grid_forget()

#         # Reset button colors
#         self.btn_home.configure(fg_color=["#3B8ED0", "#1F6AA5"])
#         self.btn_qr.configure(fg_color="transparent")
#         self.btn_img.configure(fg_color="transparent")

#         # Show selected
#         if name == "home":
#             self.home_frame.grid(row=0, column=1, sticky="nsew")
#         elif name == "qr":
#             self.qr_frame.grid(row=0, column=1, sticky="nsew")
#             self.btn_qr.configure(fg_color=["#3B8ED0", "#1F6AA5"])
#             self.btn_home.configure(fg_color="transparent")
#         elif name == "img":
#             self.img_frame.grid(row=0, column=1, sticky="nsew")
#             self.btn_img.configure(fg_color=["#3B8ED0", "#1F6AA5"])
#             self.btn_home.configure(fg_color="transparent")

#     # --- LOGIC: QR STUDIO ---
#     def generate_qr(self):
#         data = self.qr_input.get()
#         if not data:
#             messagebox.showwarning("Input Error", "Please enter text or URL.")
#             return

#         def run_gen():
#             qr = qrcode.QRCode(version=1, box_size=10, border=4)
#             qr.add_data(data)
#             qr.make(fit=True)
#             img = qr.make_image(fill_color="black", back_color="white")
            
#             # Convert to CTkImage for display
#             self.generated_qr_pil = img.convert("RGB") # Keep reference for saving
#             display_img = ctk.CTkImage(light_image=self.generated_qr_pil, dark_image=self.generated_qr_pil, size=(200, 200))
            
#             self.qr_label.configure(image=display_img, text="")
#             self.btn_save_qr.configure(state="normal")

#         # Run in thread to prevent UI freezing on large QRs
#         threading.Thread(target=run_gen).start()

#     def save_qr(self):
#         if hasattr(self, 'generated_qr_pil'):
#             file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
#             if file_path:
#                 self.generated_qr_pil.save(file_path)
#                 messagebox.showinfo("Success", "QR Code saved successfully!")

#     # --- LOGIC: IMAGE LAB ---
#     def upload_image(self):
#         file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp")])
#         if file_path:
#             self.original_image = Image.open(file_path)
#             self.current_image = self.original_image.copy()
#             self.update_image_preview()
#             self.btn_save_img.configure(state="normal")

#     def apply_filter(self):
#         if not self.original_image:
#             return

#         filter_type = self.filter_option.get()
#         img = self.original_image.copy()

#         if filter_type == "Grayscale":
#             img = ImageOps.grayscale(img)
#         elif filter_type == "Blur":
#             img = img.filter(ImageFilter.GaussianBlur(5))
#         elif filter_type == "Contour":
#             img = img.filter(ImageFilter.CONTOUR)
#         elif filter_type == "Invert":
#             # Invert requires RGB mode
#             if img.mode == 'RGBA':
#                 r,g,b,a = img.split()
#                 rgb_img = Image.merge('RGB', (r,g,b))
#                 inv_img = ImageOps.invert(rgb_img)
#                 r2,g2,b2 = inv_img.split()
#                 img = Image.merge('RGBA', (r2,g2,b2,a))
#             else:
#                 img = ImageOps.invert(img.convert("RGB"))

#         self.current_image = img
#         self.update_image_preview()

#     def update_image_preview(self):
#         # Resize for display only (preserve aspect ratio)
#         display_img = self.current_image.copy()
#         display_img.thumbnail((350, 250))
        
#         ctk_img = ctk.CTkImage(light_image=display_img, dark_image=display_img, size=display_img.size)
#         self.img_preview_lbl.configure(image=ctk_img, text="")

#     def save_image(self):
#         if self.current_image:
#             file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPG", "*.jpg")])
#             if file_path:
#                 self.current_image.save(file_path)
#                 messagebox.showinfo("Saved", "Image processed and saved.")

# if __name__ == "__main__":
#     app = OmniToolApp()
#     app.mainloop()




# latest version with background remover
import customtkinter as ctk
from tkinter import filedialog, messagebox
import qrcode
from PIL import Image, ImageFilter, ImageOps
import threading
import io

# Try importing rembg, handle error if user forgot to install
try:
    from rembg import remove
    REMBG_AVAILABLE = True
except ImportError:
    REMBG_AVAILABLE = False

# --- CONFIGURATION ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class OmniToolApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("OmniTool AI v2.0")
        self.geometry("950x650")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Assets & State
        self.current_image = None
        self.original_image = None
        self.is_processing = False
        
        # --- UI LAYOUT ---
        self.create_sidebar()
        self.create_frames()
        self.show_frame("home")

    def create_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=140, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="OMNI\nAI TOOL", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_home = ctk.CTkButton(self.sidebar_frame, text="Home", command=lambda: self.show_frame("home"))
        self.btn_home.grid(row=1, column=0, padx=20, pady=10)

        self.btn_qr = ctk.CTkButton(self.sidebar_frame, text="QR Studio", command=lambda: self.show_frame("qr"))
        self.btn_qr.grid(row=2, column=0, padx=20, pady=10)

        self.btn_img = ctk.CTkButton(self.sidebar_frame, text="Image Lab", command=lambda: self.show_frame("img"))
        self.btn_img.grid(row=3, column=0, padx=20, pady=10)

        self.label_version = ctk.CTkLabel(self.sidebar_frame, text="v2.0 AI", text_color="gray")
        self.label_version.grid(row=5, column=0, padx=20, pady=20)

    def create_frames(self):
        # 1. HOME
        self.home_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        ctk.CTkLabel(self.home_frame, text="OmniTool AI", font=ctk.CTkFont(size=40, weight="bold")).pack(pady=(150, 20))
        ctk.CTkLabel(self.home_frame, text="• QR Code Generation\n• AI Background Removal\n• Professional Image Filters", font=ctk.CTkFont(size=16)).pack(pady=10)

        # 2. QR STUDIO
        self.qr_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.qr_frame.grid_columnconfigure(0, weight=1)

        self.qr_input = ctk.CTkEntry(self.qr_frame, placeholder_text="Enter URL or Text...", width=400)
        self.qr_input.grid(row=0, column=0, pady=(40, 20))
        
        self.btn_gen_qr = ctk.CTkButton(self.qr_frame, text="Generate QR", command=self.generate_qr, fg_color="#2CC985", hover_color="#229A65")
        self.btn_gen_qr.grid(row=1, column=0, pady=10)

        self.qr_preview_frame = ctk.CTkFrame(self.qr_frame, width=250, height=250)
        self.qr_preview_frame.grid(row=2, column=0, pady=20)
        self.qr_label = ctk.CTkLabel(self.qr_preview_frame, text="Preview")
        self.qr_label.place(relx=0.5, rely=0.5, anchor="center")

        self.btn_save_qr = ctk.CTkButton(self.qr_frame, text="Save QR", command=self.save_qr, state="disabled")
        self.btn_save_qr.grid(row=3, column=0, pady=20)

        # 3. IMAGE LAB (Updated)
        self.img_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.img_frame.grid_columnconfigure((0, 1), weight=1)

        self.btn_upload = ctk.CTkButton(self.img_frame, text="Upload Image", command=self.upload_image)
        self.btn_upload.grid(row=0, column=0, columnspan=2, pady=(20, 10))

        # Filter Options including AI
        options = ["Original", "Grayscale", "Blur", "Contour", "Invert"]
        if REMBG_AVAILABLE:
            options.append("Remove Background (AI)")
        
        self.filter_option = ctk.CTkOptionMenu(self.img_frame, values=options, width=200)
        self.filter_option.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        
        self.btn_apply = ctk.CTkButton(self.img_frame, text="Apply Processing", command=self.start_image_thread, fg_color="#E59400", hover_color="#B87700")
        self.btn_apply.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        # Status Label for AI processing
        self.status_label = ctk.CTkLabel(self.img_frame, text="", text_color="#E59400")
        self.status_label.grid(row=2, column=0, columnspan=2)

        self.img_preview_lbl = ctk.CTkLabel(self.img_frame, text="No Image", width=450, height=350, fg_color="#2b2b2b", corner_radius=10)
        self.img_preview_lbl.grid(row=3, column=0, columnspan=2, pady=10, padx=20)

        self.btn_save_img = ctk.CTkButton(self.img_frame, text="Save Result", command=self.save_image, state="disabled")
        self.btn_save_img.grid(row=4, column=0, columnspan=2, pady=10)

    def show_frame(self, name):
        self.home_frame.grid_forget()
        self.qr_frame.grid_forget()
        self.img_frame.grid_forget()
        
        # Simple navigation logic
        if name == "home": self.home_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "qr": self.qr_frame.grid(row=0, column=1, sticky="nsew")
        elif name == "img": self.img_frame.grid(row=0, column=1, sticky="nsew")

    # --- QR LOGIC ---
    def generate_qr(self):
        data = self.qr_input.get()
        if not data: return
        
        def run():
            qr = qrcode.QRCode(box_size=10, border=4)
            qr.add_data(data)
            qr.make(fit=True)
            self.generated_qr_pil = qr.make_image(fill_color="black", back_color="white").convert("RGB")
            
            ctk_img = ctk.CTkImage(self.generated_qr_pil, size=(200, 200))
            self.qr_label.configure(image=ctk_img, text="")
            self.btn_save_qr.configure(state="normal")
        threading.Thread(target=run).start()

    def save_qr(self):
        f = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png")])
        if f: self.generated_qr_pil.save(f)

    # --- IMAGE LAB LOGIC ---
    def upload_image(self):
        f = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if f:
            self.original_image = Image.open(f)
            self.current_image = self.original_image.copy()
            self.update_preview()
            self.btn_save_img.configure(state="normal")
            self.status_label.configure(text="")

    def start_image_thread(self):
        if not self.original_image or self.is_processing: return
        
        # Disable button to prevent double clicks
        self.is_processing = True
        self.btn_apply.configure(state="disabled", text="Processing...")
        self.status_label.configure(text="AI is processing... This might take a moment.")
        
        threading.Thread(target=self.apply_filter).start()

    def apply_filter(self):
        try:
            filter_type = self.filter_option.get()
            img = self.original_image.copy()

            if filter_type == "Grayscale":
                img = ImageOps.grayscale(img)
            elif filter_type == "Blur":
                img = img.filter(ImageFilter.GaussianBlur(5))
            elif filter_type == "Contour":
                img = img.filter(ImageFilter.CONTOUR)
            elif filter_type == "Invert":
                img = ImageOps.invert(img.convert("RGB"))
            elif filter_type == "Remove Background (AI)":
                if REMBG_AVAILABLE:
                    # REMBG removes background
                    img = remove(img)
                else:
                    self.status_label.configure(text="Error: rembg library not found.")
                    return

            self.current_image = img
            
            # Update UI from main thread safely (using after usually preferred, but direct config works in simple cases)
            self.update_preview()
            self.status_label.configure(text=f"Applied: {filter_type}")
            
        except Exception as e:
            self.status_label.configure(text=f"Error: {str(e)}")
        finally:
            self.is_processing = False
            self.btn_apply.configure(state="normal", text="Apply Processing")

    def update_preview(self):
        # Resize for display only
        display_img = self.current_image.copy()
        display_img.thumbnail((450, 350))
        ctk_img = ctk.CTkImage(display_img, size=display_img.size)
        self.img_preview_lbl.configure(image=ctk_img, text="")

    def save_image(self):
        if self.current_image:
            f = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png")])
            if f:
                self.current_image.save(f)
                messagebox.showinfo("Saved", "Image saved successfully.")

if __name__ == "__main__":
    app = OmniToolApp()
    app.mainloop()