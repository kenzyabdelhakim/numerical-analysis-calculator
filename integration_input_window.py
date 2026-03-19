import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk

# Import the integration methods
from numerical_integration_methods.trapezoidal import trapezoidal_rule
from numerical_integration_methods.simpson import simpsons_rule
from numerical_integration_methods.romberg import romberg_integration
from numerical_integration_methods.gaussian_quadrature import gaussian_quadrature

# Import welcome window for back button
from gui.welcome_window import WelcomeWindow

class IntegrationInputWindow:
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

            # Resize the image to cover the entire window
            pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

            # Crop the image to fit the window exactly (center crop)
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

        # Integrate button - styled like the image with glossy red button
        integrate_button = tk.Button(
            self.root,
            text="INTEGRATE",
            command=self.integrate,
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
        integrate_button.place(relx=0.5, rely=0.75, anchor=tk.CENTER, width=200, height=50)

        # Back button - styled like the image with glossy red button
        back_button = tk.Button(
            self.root,
            text="BACK TO METHODS",
            command=self.back_to_welcome,
            font=('Arial', 12, 'bold'),
            bg='#cc0000',  # Red background
            fg='black',
            activebackground='#990000',
            activeforeground='black',
            padx=20,
            pady=5,
            relief=tk.RAISED,
            bd=3
        )
        back_button.place(relx=0.5, rely=0.85, anchor=tk.CENTER, width=200, height=40)

    def create_input_fields(self):
        """Create dynamic input fields based on selected method."""
        self.entries = {}

        # Starting position for the first input field
        start_y = 0.25
        spacing = 0.1  # Vertical spacing between fields
        field_count = 0

        # Function f(x)
        function_label = tk.Label(
            self.root,
            text="FUNCTION f(x) :",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',  # Bright red color
            bg='black'  # Dark background to contrast with text
        )
        function_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

        self.entries['function'] = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,  # No border
            width=25,
            bg='white',
            fg='black'  # Black text for better contrast
        )
        self.entries['function'].place(relx=0.27, rely=start_y + field_count*spacing,
                                      anchor=tk.W, width=300, height=40)
        field_count += 1

        # Lower limit (a)
        a_label = tk.Label(
            self.root,
            text="LOWER LIMIT (a) :",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'  # Dark background to contrast with text
        )
        a_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

        self.entries['a'] = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=25,
            bg='white',
            fg='black'  # Black text for better contrast
        )
        self.entries['a'].place(relx=0.27, rely=start_y + field_count*spacing,
                               anchor=tk.W, width=300, height=40)
        field_count += 1

        # Upper limit (b)
        b_label = tk.Label(
            self.root,
            text="UPPER LIMIT (b) :",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'  # Dark background to contrast with text
        )
        b_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

        self.entries['b'] = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=25,
            bg='white',
            fg='black'  # Black text for better contrast
        )
        self.entries['b'].place(relx=0.27, rely=start_y + field_count*spacing,
                               anchor=tk.W, width=300, height=40)
        field_count += 1

        # Number of intervals (n) - common to all methods
        n_label = tk.Label(
            self.root,
            text="NUMBER OF INTERVALS (n) :",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'  # Dark background to contrast with text
        )
        n_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

        self.entries['n'] = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=25,
            bg='white',
            fg='black'  # Black text for better contrast
        )
        self.entries['n'].insert(0, "100")  # Default value
        self.entries['n'].place(relx=0.27, rely=start_y + field_count*spacing,
                               anchor=tk.W, width=300, height=40)
        field_count += 1

        # Method-specific parameters
        if self.method == "Romberg Integration":
            # Tolerance
            tol_label = tk.Label(
                self.root,
                text="TOLERANCE :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            tol_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['tol'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['tol'].insert(0, "1e-6")  # Default value
            self.entries['tol'].place(relx=0.27, rely=start_y + field_count*spacing,
                                     anchor=tk.W, width=300, height=40)
            field_count += 1

            # Max iterations
            max_iter_label = tk.Label(
                self.root,
                text="MAX ITERATIONS :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            max_iter_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['max_iter'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['max_iter'].insert(0, "10")  # Default value
            self.entries['max_iter'].place(relx=0.27, rely=start_y + field_count*spacing,
                                          anchor=tk.W, width=300, height=40)

        elif self.method == "Gaussian Quadrature":
            # Number of quadrature points
            points_label = tk.Label(
                self.root,
                text="NUMBER OF POINTS :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            points_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['n_points'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white',
                fg='black'  # Black text for better contrast
            )
            self.entries['n_points'].insert(0, "5")  # Default value
            self.entries['n_points'].place(relx=0.27, rely=start_y + field_count*spacing,
                                          anchor=tk.W, width=300, height=40)

            # Add a hint about supported points
            hint_label = tk.Label(
                self.root,
                text="Supported values: 1-8 points",
                font=('Arial', 10),
                fg='white',
                bg='black'
            )
            hint_label.place(relx=0.27, rely=start_y + field_count*spacing + 0.04, anchor=tk.W)

    def integrate(self):
        """Validate inputs and perform integration."""
        try:
            # Get all input values
            function_str = self.entries['function'].get()
            a_str = self.entries['a'].get()
            b_str = self.entries['b'].get()
            n_str = self.entries['n'].get()

            # Validate inputs
            if not function_str.strip():
                messagebox.showerror("Input Error", "Function cannot be empty.")
                return

            try:
                a = float(a_str)
            except ValueError:
                messagebox.showerror("Input Error", "Lower limit must be a number.")
                return

            try:
                b = float(b_str)
            except ValueError:
                messagebox.showerror("Input Error", "Upper limit must be a number.")
                return

            if a >= b:
                messagebox.showerror("Input Error", "Lower limit must be less than upper limit.")
                return

            # Validate number of intervals (common to all methods)
            n_str = self.entries['n'].get()
            try:
                n = int(n_str)
                if n <= 0:
                    messagebox.showerror("Input Error", "Number of intervals must be positive.")
                    return
            except ValueError:
                messagebox.showerror("Input Error", "Number of intervals must be an integer.")
                return

            # Method-specific validation and integration
            if self.method == "Trapezoidal Rule":
                result = trapezoidal_rule(function_str, a, b, n)
            elif self.method == "Simpson's Rule":
                # Simpson's rule requires an even number of intervals
                if n % 2 != 0:
                    messagebox.showerror("Input Error", "Simpson's rule requires an even number of intervals.")
                    return
                result = simpsons_rule(function_str, a, b, n)
            elif self.method == "Romberg Integration":
                tol_str = self.entries['tol'].get()
                max_iter_str = self.entries['max_iter'].get()

                try:
                    tol = float(tol_str)
                    if tol <= 0:
                        messagebox.showerror("Input Error", "Tolerance must be positive.")
                        return
                except ValueError:
                    messagebox.showerror("Input Error", "Tolerance must be a number.")
                    return

                try:
                    max_iter = int(max_iter_str)
                    if max_iter <= 0:
                        messagebox.showerror("Input Error", "Maximum iterations must be positive.")
                        return
                except ValueError:
                    messagebox.showerror("Input Error", "Maximum iterations must be an integer.")
                    return

                # Perform Romberg integration with n parameter
                result = romberg_integration(function_str, a, b, n, tol, max_iter)

            elif self.method == "Gaussian Quadrature":
                n_points_str = self.entries['n_points'].get()

                try:
                    n_points = int(n_points_str)
                    if n_points <= 0:
                        messagebox.showerror("Input Error", "Number of points must be positive.")
                        return
                    if n_points > 8:
                        messagebox.showwarning("Input Warning", "Maximum supported points is 8. Using 8 points.")
                        n_points = 8
                except ValueError:
                    messagebox.showerror("Input Error", "Number of points must be an integer.")
                    return

                # Perform Gaussian Quadrature integration
                result = gaussian_quadrature(function_str, a, b, n_points)

            else:
                messagebox.showerror("Method Error", f"Method '{self.method}' not implemented.")
                return

            # Show results
            self.show_results(result, function_str, a, b, n)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def show_results(self, result, function_str, a, b, n=None):
        """Display the integration results in a new window."""
        result_window = tk.Toplevel(self.root)
        result_window.title("Integration Results")

        # Set window to full screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        result_window.geometry(f"{screen_width}x{screen_height}")
        result_window.state('zoomed')  # Maximize the window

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

            # Resize the image to cover the entire window
            pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

            # Crop the image to fit the window exactly (center crop)
            left = (new_width - window_width) // 2
            top = (new_height - window_height) // 2
            right = left + window_width
            bottom = top + window_height
            pil_image = pil_image.crop((left, top, right, bottom))

            bg_image = ImageTk.PhotoImage(pil_image)
            bg_label = tk.Label(result_window, image=bg_image)
            bg_label.image = bg_image
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading background image: {e}")
            result_window.configure(bg="black")

        # Results title
        title_label = tk.Label(
            result_window,
            text="INTEGRATION RESULTS",
            font=('Arial', 24, 'bold'),
            fg='#ff0000',
            bg='black',
            padx=20,
            pady=10
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Check if integration was successful
        if 'integral' in result and result['integral'] is not None:
            # Display the integral value
            integral_label = tk.Label(
                result_window,
                text=f"∫({function_str}) dx from {a} to {b} ≈ {result['integral']:.8f}",
                font=('Arial', 14, 'bold'),
                fg='#ff0000',
                bg='black',
                wraplength=700
            )
            integral_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

            # Display additional information
            info_text = ""
            if self.method in ["Trapezoidal Rule", "Simpson's Rule"]:
                info_text = f"Number of intervals: {n}\n"
                if 'error_estimate' in result:
                    info_text += f"Estimated error: {result['error_estimate']:.8e}"
            elif self.method == "Romberg Integration":
                info_text = f"Iterations: {result.get('iterations', 'N/A')}\n"
                if 'error' in result and isinstance(result['error'], float):
                    info_text += f"Estimated error: {result['error']:.8e}\n"
                info_text += f"Converged: {result.get('converged', False)}"

                # Display Richardson extrapolation table as text
                if 'richardson_table' in result:
                    table_str = "\nRichardson Extrapolation Table:\n"
                    table = result['richardson_table']
                    for i, row in enumerate(table):
                        table_str += f"R[{i}]: "
                        for _, val in enumerate(row[:i+1]):
                            table_str += f"{val:.8e} "
                        table_str += "\n"
                    info_text += table_str

            elif self.method == "Gaussian Quadrature":
                if 'method' in result:
                    info_text = f"{result['method']}\n"
                if 'error_estimate' in result:
                    info_text += f"Estimated error: {result['error_estimate']:.8e}"

                # Display quadrature points as text
                if 'quadrature_points' in result:
                    quad_points = result['quadrature_points']
                    info_text += "\n\nQuadrature Points and Weights:\n"
                    for i, (x, y, w) in enumerate(quad_points):
                        info_text += f"Point {i+1}: x={x:.4f}, f(x)={y:.4f}, w={w:.4f}\n"

                    # Add formula as text
                    info_text += f"\n∫({function_str})dx ≈ Σ w_i·f(x_i)\n"
                    info_text += f"= {' + '.join([f'{w:.4f}·{y:.4f}' for _, y, w in quad_points])}\n"
                    info_text += f"= {result['integral']:.8f}"

            info_label = tk.Label(
                result_window,
                text=info_text,
                font=('Arial', 12),
                fg='#ff0000',
                bg='black',
                justify=tk.LEFT,
                wraplength=700
            )
            info_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        else:
            # Display error message
            error_label = tk.Label(
                result_window,
                text=f"Integration failed: {result.get('error', 'Unknown error')}",
                font=('Arial', 14, 'bold'),
                fg='#ff0000',
                bg='black',
                wraplength=700
            )
            error_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

        # Close button
        close_button = tk.Button(
            result_window,
            text="Close",
            command=result_window.destroy,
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
        WelcomeWindow().run()

    def run(self):
        """Run the application."""
        self.root.mainloop()
