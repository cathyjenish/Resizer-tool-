import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import time
from tkinter import font as tkfont

class ImageResizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Image Resizer Tool")
        self.root.geometry("700x600")
        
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
        # Main container with border and dark theme
        container = tk.Frame(self.root, bg='#1a1a1a', bd=2, relief='solid', 
                           highlightbackground='#007bff', highlightthickness=1)
        container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Header with gradient effect
        header_frame = tk.Frame(container, bg='#2d2d2d', height=60)
        header_frame.pack(fill='x', padx=5, pady=5)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Enhanced Image Resizer Tool", 
                              font=('Segoe UI', 16, 'bold'), fg='#ffffff', bg='#2d2d2d')
        title_label.pack(pady=15)
        
        # Main content frame
        content_frame = tk.Frame(container, bg='#1a1a1a')
        content_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Input/Output folder sections with modern styling
        folder_frame = tk.Frame(content_frame, bg='#1a1a1a')
        folder_frame.pack(fill='x', pady=10)
        
        # Input folder
        input_frame = tk.Frame(folder_frame, bg='#2d2d2d', bd=1, relief='solid', padx=10, pady=10)
        input_frame.pack(fill='x', pady=5)
        
        tk.Label(input_frame, text="📁 Input Folder:", font=('Segoe UI', 10, 'bold'), 
                fg='#ffffff', bg='#2d2d2d').grid(row=0, column=0, sticky='w', pady=5)
        
        input_entry = tk.Entry(input_frame, textvariable=self.input_folder, 
                              font=('Segoe UI', 9), bg='#3d3d3d', fg='#ffffff',
                              insertbackground='#ffffff', relief='flat', bd=2)
        input_entry.grid(row=0, column=1, sticky='ew', padx=10, pady=5, ipady=5)
        
        browse_btn = tk.Button(input_frame, text="Browse", command=self.select_input_folder,
                              bg='#007bff', fg='#ffffff', font=('Segoe UI', 9, 'bold'),
                              activebackground='#0056b3', activeforeground='#ffffff',
                              relief='flat', bd=0, padx=15, pady=5, cursor='hand2')
        browse_btn.grid(row=0, column=2, padx=5)
        
        # Output folder
        output_frame = tk.Frame(folder_frame, bg='#2d2d2d', bd=1, relief='solid', padx=10, pady=10)
        output_frame.pack(fill='x', pady=5)
        
        tk.Label(output_frame, text="📂 Output Folder:", font=('Segoe UI', 10, 'bold'), 
                fg='#ffffff', bg='#2d2d2d').grid(row=0, column=0, sticky='w', pady=5)
        
        output_entry = tk.Entry(output_frame, textvariable=self.output_folder,
                               font=('Segoe UI', 9), bg='#3d3d3d', fg='#ffffff',
                               insertbackground='#ffffff', relief='flat', bd=2)
        output_entry.grid(row=0, column=1, sticky='ew', padx=10, pady=5, ipady=5)
        
        browse_out_btn = tk.Button(output_frame, text="Browse", command=self.select_output_folder,
                                  bg='#007bff', fg='#ffffff', font=('Segoe UI', 9, 'bold'),
                                  activebackground='#0056b3', activeforeground='#ffffff',
                                  relief='flat', bd=0, padx=15, pady=5, cursor='hand2')
        browse_out_btn.grid(row=0, column=2, padx=5)
        
        input_frame.grid_columnconfigure(1, weight=1)
        output_frame.grid_columnconfigure(1, weight=1)
        
        # Settings frame with Bootstrap-like card
        settings_frame = tk.LabelFrame(content_frame, text="⚙️ Resize Settings", 
                                     font=('Segoe UI', 11, 'bold'), fg='#ffffff',
                                     bg='#2d2d2d', bd=2, relief='solid', padx=15, pady=10)
        settings_frame.pack(fill='x', pady=10)
        
        # Settings grid
        settings_grid = tk.Frame(settings_frame, bg='#2d2d2d')
        settings_grid.pack(fill='x')
        
        # Width
        tk.Label(settings_grid, text="Width:", font=('Segoe UI', 9), 
                fg='#ffffff', bg='#2d2d2d').grid(row=0, column=0, sticky='w', padx=5, pady=5)
        width_entry = tk.Entry(settings_grid, textvariable=self.width_var, width=10,
                             font=('Segoe UI', 9), bg='#3d3d3d', fg='#ffffff',
                             insertbackground='#ffffff', relief='flat', bd=2)
        width_entry.grid(row=0, column=1, padx=5, pady=5, ipady=3)
        
        # Height
        tk.Label(settings_grid, text="Height:", font=('Segoe UI', 9), 
                fg='#ffffff', bg='#2d2d2d').grid(row=0, column=2, sticky='w', padx=(20, 5), pady=5)
        height_entry = tk.Entry(settings_grid, textvariable=self.height_var, width=10,
                              font=('Segoe UI', 9), bg='#3d3d3d', fg='#ffffff',
                              insertbackground='#ffffff', relief='flat', bd=2)
        height_entry.grid(row=0, column=3, padx=5, pady=5, ipady=3)
        
        # Aspect ratio checkbox
        aspect_check = tk.Checkbutton(settings_grid, text="Maintain Aspect Ratio", 
                                    variable=self.maintain_aspect,
                                    font=('Segoe UI', 9), fg='#ffffff', bg='#2d2d2d',
                                    selectcolor='#3d3d3d', activebackground='#2d2d2d',
                                    activeforeground='#ffffff')
        aspect_check.grid(row=1, column=0, columnspan=4, sticky='w', padx=5, pady=5)
        
        # Output format
        tk.Label(settings_grid, text="Format:", font=('Segoe UI', 9), 
                fg='#ffffff', bg='#2d2d2d').grid(row=2, column=0, sticky='w', padx=5, pady=5)
        format_combo = ttk.Combobox(settings_grid, textvariable=self.output_format,
                                   values=["JPEG", "PNG", "BMP", "GIF", "TIFF"],
                                   width=10, font=('Segoe UI', 9),
                                   style='Dark.TCombobox')
        format_combo.grid(row=2, column=1, padx=5, pady=5)
        
        # Quality
        tk.Label(settings_grid, text="Quality:", font=('Segoe UI', 9), 
                fg='#ffffff', bg='#2d2d2d').grid(row=2, column=2, sticky='w', padx=(20, 5), pady=5)
        quality_entry = tk.Entry(settings_grid, textvariable=self.quality_var, width=10,
                               font=('Segoe UI', 9), bg='#3d3d3d', fg='#ffffff',
                               insertbackground='#ffffff', relief='flat', bd=2)
        quality_entry.grid(row=2, column=3, padx=5, pady=5, ipady=3)
        
        # Preview frame
        preview_frame = tk.LabelFrame(content_frame, text="👁️ Preview", 
                                    font=('Segoe UI', 11, 'bold'), fg='#ffffff',
                                    bg='#2d2d2d', bd=2, relief='solid', padx=15, pady=10)
        preview_frame.pack(fill='both', expand=True, pady=10)
        
        self.preview_label = tk.Label(preview_frame, text="Select an input folder to see images",
                                    font=('Segoe UI', 10), fg='#cccccc', bg='#1a1a1a',
                                    bd=1, relief='solid', width=50, height=15)
        self.preview_label.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Progress bar
        progress_container = tk.Frame(content_frame, bg='#2d2d2d', bd=1, relief='solid', padx=10, pady=10)
        progress_container.pack(fill='x', pady=10)
        
        tk.Label(progress_container, text="Progress:", font=('Segoe UI', 9, 'bold'), 
                fg='#ffffff', bg='#2d2d2d').pack(side='left', padx=5)
        
        self.progress_bar = ttk.Progressbar(progress_container, variable=self.progress_var,
                                          maximum=100, style='Dark.Horizontal.TProgressbar')
        self.progress_bar.pack(fill='x', expand=True, padx=5, side='left')
        
        # Buttons frame with hover effects
        button_frame = tk.Frame(content_frame, bg='#1a1a1a')
        button_frame.pack(fill='x', pady=10)
        
        # Button styles
        button_style = {
            'font': ('Segoe UI', 10, 'bold'),
            'relief': 'flat',
            'bd': 0,
            'cursor': 'hand2',
            'width': 15,
            'pady': 8
        }
        
        # Preview button
        preview_btn = tk.Button(button_frame, text="👁️ Preview", command=self.preview_image,
                               bg='#17a2b8', fg='#ffffff', activebackground='#138496',
                               activeforeground='#ffffff', **button_style)
        preview_btn.pack(side='left', padx=5)
        
        # Resize button
        resize_btn = tk.Button(button_frame, text="🔄 Resize All", command=self.start_resize,
                              bg='#28a745', fg='#ffffff', activebackground='#1e7e34',
                              activeforeground='#ffffff', **button_style)
        resize_btn.pack(side='left', padx=5)
        
        # Clear button
        clear_btn = tk.Button(button_frame, text="🗑️ Clear", command=self.clear_all,
                             bg='#dc3545', fg='#ffffff', activebackground='#c82333',
                             activeforeground='#ffffff', **button_style)
        clear_btn.pack(side='left', padx=5)
        
        # Add hover effects
        for btn in [preview_btn, resize_btn, clear_btn]:
            btn.bind('<Enter>', lambda e, b=btn: b.configure(bg=self.darken_color(b['bg'])))
            btn.bind('<Leave>', lambda e, b=btn: b.configure(bg=self.lighten_color(b['bg'])))
        
        # Configure grid weights
        content_frame.grid_columnconfigure(0, weight=1)
        
    def select_input_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.input_folder.set(folder)
            self.preview_image()
    
    def select_output_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder.set(folder)
    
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
            
            # Resize for preview
            img.thumbnail((300, 200), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            
            self.preview_label.config(image=photo, text="")
            self.preview_label.image = photo
            
        except Exception as e:
            self.preview_label.config(text=f"Error loading preview: {str(e)}")
    
    def get_image_files(self):
        if not self.input_folder.get():
            return []
            
        valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.tif')
        return [f for f in os.listdir(self.input_folder.get()) 
                if f.lower().endswith(valid_extensions)]
    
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
                    
                    # Calculate new size
                    width = int(self.width_var.get())
                    height = int(self.height_var.get())
                    
                    if self.maintain_aspect.get():
                        img.thumbnail((width, height), Image.Resampling.LANCZOS)
                        new_size = img.size
                    else:
                        new_size = (width, height)
                        img = img.resize(new_size, Image.Resampling.LANCZOS)
                    
                    # Generate output filename
                    base_name = os.path.splitext(filename)[0]
                    output_ext = self.output_format.get().lower()
                    if output_ext == 'jpeg':
                        output_ext = 'jpg'
                    output_filename = f"{base_name}_resized.{output_ext}"
                    output_path = os.path.join(self.output_folder.get(), output_filename)
                    
                    # Save with appropriate settings
                    save_kwargs = {}
                    if self.output_format.get() == 'JPEG':
                        save_kwargs['quality'] = int(self.quality_var.get())
                        save_kwargs['optimize'] = True
                    
                    img.save(output_path, format=self.output_format.get(), **save_kwargs)
                    
                    # Update progress
                    progress = ((index + 1) / total_files) * 100
                    self.progress_var.set(progress)
                    
                except Exception as e:
                    print(f"Error processing {filename}: {str(e)}")
            
            messagebox.showinfo("Success", f"Resized {total_files} images successfully!")
            self.progress_var.set(0)
            print("Success", f"Resized {total_files} images successfully!")
            
        except ValueError as e:
            messagebox.showerror("Error", "Please enter valid numbers for width, height, and quality")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def clear_all(self):
        self.input_folder.set("")
        self.output_folder.set("")
        self.width_var.set("800")
        self.height_var.set("600")
        self.progress_var.set(0)
        self.preview_label.config(text="Select an input folder to see images", image="")
    
    def darken_color(self, color):
        """Darken a color for hover effect"""
        color_map = {
            '#17a2b8': '#138496',
            '#28a745': '#1e7e34',
            '#dc3545': '#c82333',
            '#007bff': '#0056b3'
        }
        return color_map.get(color, color)
    
    def lighten_color(self, color):
        """Lighten a color for hover effect"""
        color_map = {
            '#138496': '#17a2b8',
            '#1e7e34': '#28a745',
            '#c82333': '#dc3545',
            '#0056b3': '#007bff'
        }
        return color_map.get(color, color)

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageResizerApp(root)
    root.mainloop()
