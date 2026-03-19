import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Import the IVP methods
from numerical_ivp_methods.euler import euler_method
from numerical_ivp_methods.heun import heun_method
from numerical_ivp_methods.rk4 import rk4_method

# Import welcome window for back button
from gui.welcome_window import WelcomeWindow

class IVPInputWindow:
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

            # Make sure the background is at the back
            self.bg_label.lower()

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
        title_label.lift()  # Ensure title is above background

        # Dictionary to store entry widgets
        self.entries = {}

        # Create input fields based on method
        self.create_input_fields()

        # Solve button - styled like the image with glossy red button
        solve_button = tk.Button(
            self.root,
            text="SOLVE",
            command=self.solve,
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
        solve_button.place(relx=0.5, rely=0.7, anchor=tk.CENTER)
        solve_button.lift()  # Ensure button is above background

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
        back_button.lift()  # Ensure button is above background

    def create_input_fields(self):
        """Create input fields based on the selected method"""
        # Common fields for all IVP methods
        fields = [
            {"name": "function", "label": "Function f(t,y)", "default": "y", "row": 0},
            {"name": "y0", "label": "Initial Value y(t0)", "default": "1", "row": 1},
            {"name": "t0", "label": "Initial Time t0", "default": "0", "row": 2},
            {"name": "tf", "label": "Final Time tf", "default": "10", "row": 3},
            {"name": "h", "label": "Step Size h", "default": "0.1", "row": 4}
        ]

        # Create a frame for the input fields with higher z-order
        input_frame = tk.Frame(self.root, bg='black')
        input_frame.place(relx=0.5, rely=0.4, anchor=tk.CENTER)

        # Ensure the frame is raised above the background
        input_frame.lift()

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

    def solve(self):
        """Validate inputs and solve the IVP"""
        try:
            # Get input values
            function_str = self.entries['function'].get()
            y0_str = self.entries['y0'].get()
            t0_str = self.entries['t0'].get()
            tf_str = self.entries['tf'].get()
            h_str = self.entries['h'].get()

            # Validate and convert inputs
            try:
                y0 = float(y0_str)
                t0 = float(t0_str)
                tf = float(tf_str)
                h = float(h_str)
            except ValueError:
                messagebox.showerror("Input Error", "All numerical inputs must be valid numbers.")
                return

            # Additional validation
            if tf <= t0:
                messagebox.showerror("Input Error", "Final time must be greater than initial time.")
                return

            if h <= 0:
                messagebox.showerror("Input Error", "Step size must be positive.")
                return

            # Call the appropriate method
            if self.method == "Euler's Method":
                result = euler_method(function_str, y0, t0, tf, h)
            elif self.method == "Modified Euler's Method":
                result = heun_method(function_str, y0, t0, tf, h)
            elif self.method == "Runge-Kutta Method (RK4)":
                result = rk4_method(function_str, y0, t0, tf, h)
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

        # Create a frame for the plot
        plot_frame = tk.Frame(results_window, bg='black')
        plot_frame.place(relx=0.5, rely=0.45, anchor=tk.CENTER, width=800, height=400)

        # Create the plot
        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('black')
        ax.set_facecolor('black')

        # Plot the solution
        t_points = result['time_points']
        y_points = result['solution']
        ax.plot(t_points, y_points, 'r-', linewidth=2, label='Numerical Solution')

        # Set labels and title
        ax.set_xlabel('t', color='white')
        ax.set_ylabel('y', color='white')
        ax.set_title(f'Solution of dy/dt = {function_str}', color='white')

        # Set grid and legend
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best')

        # Set tick colors
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')

        # Set spine colors
        for spine in ax.spines.values():
            spine.set_color('white')

        # Embed the plot in the tkinter window
        canvas = FigureCanvasTkAgg(fig, master=plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Create a frame for the solution data
        data_frame = tk.Frame(results_window, bg='black')
        data_frame.place(relx=0.5, rely=0.75, anchor=tk.CENTER, width=800, height=200)

        # Display solution information
        info_text = scrolledtext.ScrolledText(data_frame, width=80, height=10, bg='black', fg='white')
        info_text.pack(fill=tk.BOTH, expand=True)

        # Insert solution information
        info_text.insert(tk.END, f"Method: {self.method}\n")
        info_text.insert(tk.END, f"Function: dy/dt = {function_str}\n")
        info_text.insert(tk.END, f"Initial Value: y({result['time_points'][0]}) = {result['initial_value']}\n")
        info_text.insert(tk.END, f"Step Size: {result['step_size']}\n")
        info_text.insert(tk.END, f"Number of Steps: {len(result['time_points'])}\n")
        info_text.insert(tk.END, f"Final Value: y({result['time_points'][-1]}) = {result['solution'][-1]}\n\n")

        info_text.insert(tk.END, "Sample of Solution Points (t, y):\n")
        # Display a sample of points (first 5, last 5)
        n_points = len(result['time_points'])
        if n_points <= 10:
            for i in range(n_points):
                info_text.insert(tk.END, f"({result['time_points'][i]:.4f}, {result['solution'][i]:.6f})\n")
        else:
            for i in range(5):
                info_text.insert(tk.END, f"({result['time_points'][i]:.4f}, {result['solution'][i]:.6f})\n")
            info_text.insert(tk.END, "...\n")
            for i in range(n_points-5, n_points):
                info_text.insert(tk.END, f"({result['time_points'][i]:.4f}, {result['solution'][i]:.6f})\n")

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
