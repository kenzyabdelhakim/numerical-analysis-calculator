import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Import the differentiation methods
from methods.numerical_differentiation import (
    forward_difference, backward_difference, central_difference,
    three_point_forward, three_point_backward
)

# Import welcome window for back button
from gui.welcome_window import WelcomeWindow

class DifferentiationInputWindow:
    def __init__(self, method):
        self.method = method
        self.root = tk.Tk()
        self.root.title(f"{method} - Input Parameters")

        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window size to full screen
        self.root.geometry(f"{screen_width}x{screen_height}")
        # Set window to maximized state for true full screen
        self.root.state('zoomed')

        # Configure with black background
        self.root.configure(bg="black")

        # Try to load the background image
        try:
            image_path = r"C:/Users/Data/.ipython/profile_default/Numerical Methods/pic/back.png"
            image_path = image_path.replace("\\", "/")
            pil_image = Image.open(image_path)

            # Get window dimensions
            window_width = screen_width
            window_height = screen_height

            # Calculate the scaling factor to cover the entire window
            img_width, img_height = pil_image.size
            width_ratio = window_width / img_width
            height_ratio = window_height / img_height

            # Use the larger ratio to ensure the image covers the entire window
            scale_factor = max(width_ratio, height_ratio)

            # Calculate new dimensions
            new_width = int(img_width * scale_factor)
            new_height = int(img_height * scale_factor)

            # Resize the image
            pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

            # Crop the image to fit the window exactly
            left = (new_width - window_width) // 2
            top = (new_height - window_height) // 2
            right = left + window_width
            bottom = top + window_height
            pil_image = pil_image.crop((left, top, right, bottom))

            # Convert PIL image to Tkinter PhotoImage
            self.bg_image = ImageTk.PhotoImage(pil_image)

            # Create a label to display the image as background
            self.bg_label = tk.Label(self.root, image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        except Exception as e:
            print(f"Error loading image: {e}")
            self.root.configure(bg="black")  # Fallback to black background

        # Title label
        title_label = tk.Label(
            self.root,
            text=f"{method}",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='black'
        )
        title_label.place(relx=0.5, rely=0.15, anchor=tk.CENTER)

        # Create input fields based on method
        self.create_input_fields()

        # Differentiate button - styled like the image with glossy red button
        differentiate_button = tk.Button(
            self.root,
            text="DIFFERENTIATE",
            command=self.differentiate,
            font=('Arial', 16, 'bold'),
            bg='#cc0000',  # Red background
            fg='black',
            activebackground='#990000',
            activeforeground='black',
            padx=30,
            pady=10,
            relief=tk.RAISED,
            bd=3
        )
        differentiate_button.place(relx=0.5, rely=0.7, anchor=tk.CENTER)

        # Back button
        back_button = tk.Button(
            self.root,
            text="Back to Menu",
            command=self.back_to_welcome,
            font=('Arial', 12),
            bg='#cc0000',
            fg='black',
            activebackground='#990000',
            activeforeground='black',
            padx=20,
            pady=5
        )
        back_button.place(relx=0.5, rely=0.8, anchor=tk.CENTER)

        # Dictionary to store entry widgets
        self.entries = {}

    def create_input_fields(self):
        """Create input fields based on the selected method"""
        # Common fields for all differentiation methods
        fields = [
            {"name": "function", "label": "Function f(x)", "default": "x**2", "row": 0},
            {"name": "x", "label": "Point x", "default": "1", "row": 1},
            {"name": "h", "label": "Step Size h", "default": "0.01", "row": 2}
        ]

        # Create a frame for the input fields
        input_frame = tk.Frame(self.root, bg='black')
        input_frame.place(relx=0.5, rely=0.4, anchor=tk.CENTER)

        # Create labels and entry widgets for each field
        for field in fields:
            label = tk.Label(
                input_frame,
                text=field["label"] + ":",
                font=('Arial', 12),
                fg='white',
                bg='black'
            )
            label.grid(row=field["row"], column=0, padx=10, pady=10, sticky=tk.W)

            entry = tk.Entry(input_frame, width=30, font=('Arial', 12))
            entry.insert(0, field["default"])
            entry.grid(row=field["row"], column=1, padx=10, pady=10)

            self.entries[field["name"]] = entry

    def differentiate(self):
        """Validate inputs and compute the derivative"""
        try:
            # Get input values
            function_str = self.entries['function'].get()
            x_str = self.entries['x'].get()
            h_str = self.entries['h'].get()

            # Validate and convert inputs
            try:
                x = float(x_str)
                h = float(h_str)
            except ValueError:
                messagebox.showerror("Input Error", "All numerical inputs must be valid numbers.")
                return

            # Additional validation
            if h <= 0:
                messagebox.showerror("Input Error", "Step size must be positive.")
                return

            # Call the appropriate method
            if self.method == "Forward Difference":
                result = forward_difference(function_str, x, h)
            elif self.method == "Backward Difference":
                result = backward_difference(function_str, x, h)
            elif self.method == "Central Difference":
                result = central_difference(function_str, x, h)
            elif self.method == "3-Point Forward Difference":
                result = three_point_forward(function_str, x, h)
            elif self.method == "3-Point Backward Difference":
                result = three_point_backward(function_str, x, h)
            else:
                messagebox.showerror("Method Error", f"Method '{self.method}' not implemented.")
                return

            # Check for errors
            if 'error' in result:
                messagebox.showerror("Calculation Error", result['error'])
                return

            # Show results
            self.show_results(result, function_str)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def show_results(self, result, function_str):
        """Display the results in a new window"""
        results_window = tk.Toplevel(self.root)
        results_window.title(f"{self.method} - Results")

        # Set window to full screen
        screen_width = results_window.winfo_screenwidth()
        screen_height = results_window.winfo_screenheight()
        results_window.geometry(f"{screen_width}x{screen_height}")
        results_window.state('zoomed')  # Maximize the window

        # Configure with black background
        results_window.configure(bg="black")

        # Try to load the background image
        try:
            image_path = r"C:/Users/Data/.ipython/profile_default/Numerical Methods/pic/back.png"
            image_path = image_path.replace("\\", "/")
            pil_image = Image.open(image_path)

            # Resize and crop as before
            window_width = screen_width
            window_height = screen_height
            img_width, img_height = pil_image.size
            width_ratio = window_width / img_width
            height_ratio = window_height / img_height
            scale_factor = max(width_ratio, height_ratio)
            new_width = int(img_width * scale_factor)
            new_height = int(img_height * scale_factor)
            pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)
            left = (new_width - window_width) // 2
            top = (new_height - window_height) // 2
            right = left + window_width
            bottom = top + window_height
            pil_image = pil_image.crop((left, top, right, bottom))
            bg_image = ImageTk.PhotoImage(pil_image)
            bg_label = tk.Label(results_window, image=bg_image)
            bg_label.image = bg_image  # Keep a reference
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading image: {e}")
            results_window.configure(bg="black")  # Fallback to black background

        # Title label
        title_label = tk.Label(
            results_window,
            text=f"{self.method} - Results",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='black'
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Create a frame for the results
        results_frame = tk.Frame(results_window, bg='black')
        results_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=800, height=400)

        # Display results information
        info_text = scrolledtext.ScrolledText(results_frame, width=80, height=20, bg='black', fg='white')
        info_text.pack(fill=tk.BOTH, expand=True)
        
        # Insert results information
        info_text.insert(tk.END, f"Method: {self.method}\n")
        info_text.insert(tk.END, f"Function: f(x) = {function_str}\n")
        info_text.insert(tk.END, f"Point: x = {result['x']}\n")
        info_text.insert(tk.END, f"Step Size: h = {result['h']}\n\n")
        
        info_text.insert(tk.END, f"Derivative Value: f'({result['x']}) ≈ {result['derivative']:.10f}\n")
        
        if 'error_estimate' in result and not np.isnan(result['error_estimate']):
            info_text.insert(tk.END, f"Error Estimate: {result['error_estimate']:.10f}\n\n")
        else:
            info_text.insert(tk.END, "Error Estimate: Not available\n\n")
        
        # Display method-specific information
        info_text.insert(tk.END, "Method Details:\n")
        
        if self.method == "Forward Difference":
            info_text.insert(tk.END, "Formula: f'(x) ≈ [f(x+h) - f(x)] / h\n")
            info_text.insert(tk.END, f"f(x) = {result['f(x)']:.10f}\n")
            info_text.insert(tk.END, f"f(x+h) = {result['f(x+h)']:.10f}\n")
        
        elif self.method == "Backward Difference":
            info_text.insert(tk.END, "Formula: f'(x) ≈ [f(x) - f(x-h)] / h\n")
            info_text.insert(tk.END, f"f(x) = {result['f(x)']:.10f}\n")
            info_text.insert(tk.END, f"f(x-h) = {result['f(x-h)']:.10f}\n")
        
        elif self.method == "Central Difference":
            info_text.insert(tk.END, "Formula: f'(x) ≈ [f(x+h) - f(x-h)] / (2h)\n")
            info_text.insert(tk.END, f"f(x+h) = {result['f(x+h)']:.10f}\n")
            info_text.insert(tk.END, f"f(x-h) = {result['f(x-h)']:.10f}\n")
        
        elif self.method == "3-Point Forward Difference":
            info_text.insert(tk.END, "Formula: f'(x) ≈ [-3f(x) + 4f(x+h) - f(x+2h)] / (2h)\n")
            info_text.insert(tk.END, f"f(x) = {result['f(x)']:.10f}\n")
            info_text.insert(tk.END, f"f(x+h) = {result['f(x+h)']:.10f}\n")
            info_text.insert(tk.END, f"f(x+2h) = {result['f(x+2h)']:.10f}\n")
        
        elif self.method == "3-Point Backward Difference":
            info_text.insert(tk.END, "Formula: f'(x) ≈ [3f(x) - 4f(x-h) + f(x-2h)] / (2h)\n")
            info_text.insert(tk.END, f"f(x) = {result['f(x)']:.10f}\n")
            info_text.insert(tk.END, f"f(x-h) = {result['f(x-h)']:.10f}\n")
            info_text.insert(tk.END, f"f(x-2h) = {result['f(x-2h)']:.10f}\n")
        
        info_text.configure(state='disabled')  # Make read-only

        # Close button
        close_button = tk.Button(
            results_window,
            text="Close",
            command=results_window.destroy,
            font=('Arial', 12, 'bold'),
            bg='#cc0000',
            fg='black',
            activebackground='#990000',
            activeforeground='black',
            padx=20,
            pady=5,
            relief=tk.RAISED,
            bd=3
        )
        close_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER, width=150, height=40)

    def back_to_welcome(self):
        """Return to the welcome window."""
        self.root.destroy()
        welcome = WelcomeWindow()
        welcome.run()

    def run(self):
        """Start the main event loop."""
        self.root.mainloop()
