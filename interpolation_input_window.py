import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk

# Import the interpolation methods
from numerical_interpolation_methods.la_grange import lagrange_interpolation
from numerical_interpolation_methods.newton_divided_difference import newton_divided_difference

# Import welcome window for back button
from gui.welcome_window import WelcomeWindow

class InterpolationInputWindow:
    def __init__(self, method):
        self.method = method
        self.root = tk.Tk()
        self.root.title(f"{method} - Input Parameters")

        # Set window to full screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}")
        self.root.state('zoomed')  # Maximize the window

        # Load the background image
        try:
            # Try to load with PIL (supports more formats)
            image_path = r"C:/Users/Data/.ipython/profile_default/Numerical Methods/pic/back.png"
            # Convert backslashes to forward slashes for better compatibility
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
            resized_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

            # Crop to fit window exactly
            left = (new_width - window_width) // 2
            top = (new_height - window_height) // 2
            right = left + window_width
            bottom = top + window_height
            cropped_image = resized_image.crop((left, top, right, bottom))

            # Convert to PhotoImage
            self.bg_image = ImageTk.PhotoImage(cropped_image)

            # Create a label to display the image as background
            bg_label = tk.Label(self.root, image=self.bg_image)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            print(f"Successfully loaded background image from {image_path}")
        except Exception as e:
            print(f"Error loading background image: {e}")
            # If image loading fails, use a black background
            self.root.configure(bg="black")

        # Title - large red text at the top
        title_label = tk.Label(
            self.root,
            text=method.upper(),
            font=('Arial', 24, 'bold'),
            fg='#ff0000',  # Bright red color like in the image
            bg='black',  # Dark background to contrast with text
            padx=20,
            pady=10
        )
        title_label.place(relx=0.5, rely=0.15, anchor=tk.CENTER)

        # Create input fields based on method
        self.create_input_fields()

        # Interpolate button - styled like the image with glossy red button
        interpolate_button = tk.Button(
            self.root,
            text="INTERPOLATE",
            command=self.interpolate,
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
        interpolate_button.place(relx=0.5, rely=0.7, anchor=tk.CENTER)

        # Back button - to return to welcome window
        back_button = tk.Button(
            self.root,
            text="Back",
            command=self.go_back,
            font=('Arial', 10, 'bold'),
            bg='#cc0000',
            fg='white',
            activebackground='#990000',
            activeforeground='white',
            padx=10,
            pady=5,
            relief=tk.RAISED,
            bd=2
        )
        back_button.place(relx=0.1, rely=0.9, anchor=tk.CENTER, width=100, height=30)

    def create_input_fields(self):
        """Create dynamic input fields based on selected method."""
        self.entries = {}

        # Starting position for the first input field
        start_y = 0.25
        spacing = 0.1  # Vertical spacing between fields
        field_count = 0

        if self.method in ["Lagrange Interpolation", "Newton Divided Difference"]:
            # X Points
            x_points_label = tk.Label(
                self.root,
                text="X POINTS (comma separated) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',  # Bright red color
                bg='black'  # Dark background to contrast with text
            )
            x_points_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x_points'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,  # No border
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['x_points'].place(relx=0.27, rely=start_y + field_count*spacing,
                                      anchor=tk.W, width=300, height=40)
            field_count += 1

            # Y Points
            y_points_label = tk.Label(
                self.root,
                text="Y POINTS (comma separated) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',  # Bright red color
                bg='black'  # Dark background to contrast with text
            )
            y_points_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['y_points'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,  # No border
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['y_points'].place(relx=0.27, rely=start_y + field_count*spacing,
                                      anchor=tk.W, width=300, height=40)
            field_count += 1

            # X value to interpolate at (optional)
            x_interp_label = tk.Label(
                self.root,
                text="X VALUE TO INTERPOLATE (optional) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',  # Bright red color
                bg='black'  # Dark background to contrast with text
            )
            x_interp_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x_interp'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,  # No border
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['x_interp'].place(relx=0.27, rely=start_y + field_count*spacing,
                                      anchor=tk.W, width=300, height=40)

    def interpolate(self):
        """Validate inputs and perform interpolation."""
        try:
            if self.method in ["Lagrange Interpolation", "Newton Divided Difference"]:
                # Get input values
                x_points_str = self.entries['x_points'].get()
                y_points_str = self.entries['y_points'].get()
                x_interp_str = self.entries['x_interp'].get()

                # Validate inputs
                if not x_points_str.strip() or not y_points_str.strip():
                    messagebox.showerror("Input Error", "X and Y points cannot be empty.")
                    return

                try:
                    # Parse comma-separated values
                    x_points = [float(x.strip()) for x in x_points_str.split(',')]
                    y_points = [float(y.strip()) for y in y_points_str.split(',')]
                except ValueError:
                    messagebox.showerror("Input Error", "X and Y points must be valid numbers separated by commas.")
                    return

                # Check if the number of x and y points match
                if len(x_points) != len(y_points):
                    messagebox.showerror("Input Error", "Number of X and Y points must be the same.")
                    return

                # Check if there are enough points for interpolation
                if len(x_points) < 2:
                    messagebox.showerror("Input Error", "At least 2 points are required for interpolation.")
                    return

                # Check if x points are unique
                if len(x_points) != len(set(x_points)):
                    messagebox.showerror("Input Error", "X points must be unique.")
                    return

                # Perform interpolation based on selected method
                if self.method == "Lagrange Interpolation":
                    result = lagrange_interpolation(x_points, y_points)
                elif self.method == "Newton Divided Difference":
                    result = newton_divided_difference(x_points, y_points)

                # If x_interp is provided, calculate the interpolated value
                x_interp_value = None
                if x_interp_str.strip():
                    try:
                        x_interp_value = float(x_interp_str)
                        y_interp_value = result['polynomial'](x_interp_value)
                        result['interpolated_value'] = y_interp_value
                        result['interpolated_at'] = x_interp_value
                    except ValueError:
                        messagebox.showerror("Input Error", "X value to interpolate must be a valid number.")
                        return

                # Show results
                self.show_results(result, x_points, y_points, x_interp_value)
            else:
                messagebox.showerror("Method Error", f"Method '{self.method}' not implemented.")
                return

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def show_results(self, result, x_points, y_points, x_interp=None):
        """Display the interpolation results in a new window."""
        # Create a new window for results
        results_window = tk.Toplevel(self.root)
        results_window.title(f"{self.method} - Results")

        # Set window to full screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        results_window.geometry(f"{screen_width}x{screen_height}")
        results_window.state('zoomed')  # Maximize the window
        results_window.transient(self.root)  # Make it a child of the main window

        # Load the background image for the results window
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
            resized_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

            # Crop to fit window exactly
            left = (new_width - window_width) // 2
            top = (new_height - window_height) // 2
            right = left + window_width
            bottom = top + window_height
            cropped_image = resized_image.crop((left, top, right, bottom))

            # Convert to PhotoImage
            bg_image = ImageTk.PhotoImage(cropped_image)

            # Create a label to display the image as background
            bg_label = tk.Label(results_window, image=bg_image)
            bg_label.image = bg_image  # Keep a reference to prevent garbage collection
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            print(f"Successfully loaded background image for results window")
        except Exception as e:
            print(f"Error loading background image for results window: {e}")
            # If image loading fails, use a black background
            results_window.configure(bg="black")

        # Title
        title_label = tk.Label(
            results_window,
            text=f"{self.method} RESULTS",
            font=('Arial', 24, 'bold'),
            fg='#ff0000',  # Bright red color
            bg='black'  # Dark background to contrast with text
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Display data points as text
        points_label = tk.Label(
            results_window,
            text="Data Points:",
            font=('Arial', 14, 'bold'),
            fg='white',
            bg='black'
        )
        points_label.place(relx=0.5, rely=0.25, anchor=tk.CENTER)

        # Create a scrolled text widget for the data points
        points_text = scrolledtext.ScrolledText(
            results_window,
            font=('Arial', 12),
            width=60,
            height=5,
            wrap=tk.WORD,
            bg='black',
            fg='white'
        )
        points_text.place(relx=0.5, rely=0.35, anchor=tk.CENTER)

        # Format the data points
        points_str = ""
        for i, (x, y) in enumerate(zip(x_points, y_points)):
            points_str += f"Point {i+1}: ({x:.4f}, {y:.4f})\n"
        points_text.insert(tk.END, points_str)
        points_text.configure(state='disabled')  # Make it read-only

        # Display the polynomial expression
        expr_label = tk.Label(
            results_window,
            text="Interpolation Polynomial:",
            font=('Arial', 14, 'bold'),
            fg='white',
            bg='black'
        )
        expr_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Create a scrolled text widget for the expression
        expr_text = scrolledtext.ScrolledText(
            results_window,
            font=('Arial', 12),
            width=60,
            height=4,
            wrap=tk.WORD,
            bg='black',
            fg='white'
        )
        expr_text.place(relx=0.5, rely=0.6, anchor=tk.CENTER)
        expr_text.insert(tk.END, result['expression'])
        expr_text.configure(state='disabled')  # Make it read-only

        # If x_interp is provided, display the interpolated value
        if x_interp is not None:
            interp_label = tk.Label(
                results_window,
                text=f"Interpolated value at x = {x_interp:.4f}: {result['interpolated_value']:.6f}",
                font=('Arial', 14, 'bold'),
                fg='white',
                bg='black'
            )
            interp_label.place(relx=0.5, rely=0.7, anchor=tk.CENTER)

        # Close button
        close_button = tk.Button(
            results_window,
            text="Close",
            command=results_window.destroy,
            font=('Arial', 10, 'bold'),
            bg='#cc0000',
            fg='white',
            activebackground='#990000',
            activeforeground='white',
            padx=10,
            pady=5,
            relief=tk.RAISED,
            bd=2
        )
        close_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER, width=100, height=30)

    def go_back(self):
        """Return to the welcome window."""
        self.root.destroy()
        welcome = WelcomeWindow()
        welcome.run()

    def run(self):
        """Start the main event loop."""
        self.root.mainloop()
