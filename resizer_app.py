import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading

class ImageResizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Image Resizer Tool")
        self.root.geometry("750x650")
        self.root.configure(bg="#f0f2f5")  # Light background color
        
        # Variables
        self.input_folder = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.width_var = tk.StringVar(value="800")
        self.height_var = tk.StringVar(value="600")
        self.maintain_aspect = tk.BooleanVar(value=True)
        self.output_format = tk.StringVar(value="JPEG")
        self.quality_var = tk.StringVar(value="85")
        self.progress_var = tk.DoubleVar()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # --- Input Folder ---
        ttk.Label(main_frame, text="Input Folder:", font=("Helvetica", 11, "bold")).grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_folder, width=55).grid(row=0, column=1, padx=5)
        ttk.Button(main_frame, text="Browse", command=self.select_input_folder, width=12).grid(row=0, column=2)
        
        # --- Output Folder ---
        ttk.Label(main_frame, text="Output Folder:", font=("Helvetica", 11, "bold")).grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_folder, width=55).grid(row=1, column=1, padx=5)
        ttk.Button(main_frame, text="Browse", command=self.select_output_folder, width=12).grid(row=1, column=2)
        
        # --- Settings Frame ---
        settings_frame = ttk.LabelFrame(main_frame, text="Resize Settings", padding="10")
        settings_frame.grid(row=2, column=0, columnspan=3, pady=15, sticky=(tk.W, tk.E))
        
        # Width & Height
        ttk.Label(settings_frame, text="Width:", font=("Helvetica", 10)).grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(settings_frame, textvariable=self.width_var, width=12).grid(row=0, column=1, padx=5)
        ttk.Label(settings_frame, text="Height:", font=("Helvetica", 10)).grid(row=0, column=2, sticky=tk.W, padx=(20,5))
        ttk.Entry(settings_frame, textvariable=self.height_var, width=12).grid(row=0, column=3, padx=5)
        
        # Aspect ratio
        ttk.Checkbutton(settings_frame, text="Maintain Aspect Ratio", variable=self.maintain_aspect).grid(
            row=1, column=0, columnspan=4, pady=8, sticky=tk.W)
        
        # Output format & quality
        ttk.Label(settings_frame, text="Output Format:", font=("Helvetica", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        format_combo = ttk.Combobox(settings_frame, textvariable=self.output_format, 
                                    values=["JPEG", "PNG", "BMP", "GIF", "TIFF"], width=12)
        format_combo.grid(row=2, column=1, padx=5)
        
        ttk.Label(settings_frame, text="Quality:", font=("Helvetica", 10)).grid(row=2, column=2, sticky=tk.W, padx=(20,5))
        ttk.Entry(settings_frame, textvariable=self.quality_var, width=12).grid(row=2, column=3, padx=5)
        
        # --- Preview Frame ---
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding="10")
        preview_frame.grid(row=3, column=0, columnspan=3, pady=15, sticky=(tk.W, tk.E))
        
        self.preview_label = ttk.Label(preview_frame, text="Select an input folder to preview images")
        self.preview_label.pack(pady=10)
        
        # --- Progress Bar ---
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100, length=680)
        self.progress_bar.grid(row=4, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        # --- Buttons ---
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=15)
        
        ttk.Button(button_frame, text="Preview First Image", command=self.preview_image, width=20).pack(side=tk.LEFT, padx=8)
        ttk.Button(button_frame, text="Resize All Images", command=self.start_resize, width=20).pack(side=tk.LEFT, padx=8)
        ttk.Button(button_frame, text="Clear", command=self.clear_all, width=12).pack(side=tk.LEFT, padx=8)
    
    # --- Folder Selection ---
    def select_input_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.input_folder.set(folder)
            self.preview_image()
    
    def select_output_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder.set(folder)
    
    # --- Preview ---
    def preview_image(self):
        if not self.input_folder.get():
            messagebox.showwarning("Warning", "Please select an input folder first")
            return
            
        image_files = self.get_image_files()
        if not image_files:
            self.preview_label.config(text="No images found in input folder")
            return
            
        try:
            img_path = os.path.join(self.input_folder.get(), image_files[0])
            img = Image.open(img_path)
            img.thumbnail((400, 250), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.preview_label.config(image=photo, text="")
            self.preview_label.image = photo
        except Exception as e:
            self.preview_label.config(text=f"Error loading preview: {str(e)}")
    
    # --- Helper ---
    def get_image_files(self):
        if not self.input_folder.get():
            return []
        valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.tif')
        return [f for f in os.listdir(self.input_folder.get()) if f.lower().endswith(valid_extensions)]
    
    # --- Resize Process ---
    def start_resize(self):
        if not self.input_folder.get() or not self.output_folder.get():
            messagebox.showwarning("Warning", "Please select both input and output folders")
            return
        thread = threading.Thread(target=self.resize_images)
        thread.daemon = True
        thread.start()
    
    def resize_images(self):
        try:
            image_files = self.get_image_files()
            if not image_files:
                messagebox.showwarning("Warning", "No image files found in input folder")
                return
            
            total_files = len(image_files)
            os.makedirs(self.output_folder.get(), exist_ok=True)
            
            for index, filename in enumerate(image_files):
                try:
                    img_path = os.path.join(self.input_folder.get(), filename)
                    img = Image.open(img_path)
                    width = int(self.width_var.get())
                    height = int(self.height_var.get())
                    
                    if self.maintain_aspect.get():
                        img.thumbnail((width, height), Image.Resampling.LANCZOS)
                    else:
                        img = img.resize((width, height), Image.Resampling.LANCZOS)
                    
                    base_name = os.path.splitext(filename)[0]
                    output_ext = self.output_format.get().lower()
                    if output_ext == 'jpeg':
                        output_ext = 'jpg'
                    output_filename = f"{base_name}_resized.{output_ext}"
                    output_path = os.path.join(self.output_folder.get(), output_filename)
                    
                    save_kwargs = {}
                    if self.output_format.get() == 'JPEG':
                        save_kwargs['quality'] = int(self.quality_var.get())
                        save_kwargs['optimize'] = True
                    
                    img.save(output_path, format=self.output_format.get(), **save_kwargs)
                    self.progress_var.set(((index+1)/total_files)*100)
                    
                except Exception as e:
                    print(f"Error processing {filename}: {str(e)}")
            
            messagebox.showinfo("Success", f"Resized {total_files} images successfully!")
            self.progress_var.set(0)
            print("Success", f"Resized {total_files} images successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for width, height, and quality")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    # --- Clear ---
    def clear_all(self):
        self.input_folder.set("")
        self.output_folder.set("")
        self.width_var.set("800")
        self.height_var.set("600")
        self.progress_var.set(0)
        self.preview_label.config(text="Select an input folder to preview images", image="")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageResizerApp(root)
    root.mainloop()
