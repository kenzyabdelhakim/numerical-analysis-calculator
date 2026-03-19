import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Import methods
from methods.curve_fitting import curve_fit

class CurveFittingWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Curve Fitting")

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

            # Configure the root window background to black
            self.root.configure(bg="black")

            print(f"Successfully loaded background image from {image_path}")
        except Exception as e:
            print(f"Error loading background image: {e}")
            # If image loading fails, use a black background
            self.root.configure(bg="black")

        # No frames - place elements directly on background

        # Title - large red text at the top
        title_label = tk.Label(
            self.root,
            text="CURVE FITTING",
            font=('Arial', 24, 'bold'),
            fg='#ff0000',  # Bright red color like in the image
            bg='black',  # Dark background to contrast with text
            padx=20,
            pady=10
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Create input fields
        self.create_input_fields()

        # Create a frame for the buttons at the bottom
        button_frame = tk.Frame(self.root, bg='black')
        button_frame.place(relx=0.5, rely=0.85, anchor=tk.CENTER)

        # Button style for all buttons
        button_style = {
            'font': ('Arial', 12, 'bold'),
            'bg': '#cc0000',  # Red background
            'fg': 'white',
            'activebackground': '#990000',
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'bd': 3,
            'height': 2
        }

        # Back button - styled like the welcome page buttons
        back_button = tk.Button(
            button_frame,
            text="BACK TO METHODS",
            command=self.back_to_welcome,
            width=15,
            **button_style
        )
        back_button.pack(side=tk.LEFT, padx=10)

        # Solve button - styled like the welcome page buttons
        solve_button = tk.Button(
            button_frame,
            text="FIT CURVE",
            command=self.fit_curve,
            width=15,
            **button_style
        )
        solve_button.pack(side=tk.LEFT, padx=10)

    def create_input_fields(self):
        """Create input fields for curve fitting"""
        # Starting position for the first input field
        self.start_y = 0.15
        self.spacing = 0.06  # Vertical spacing between fields - reduced to fit all elements

        # Fit type selection title
        fit_type_label = tk.Label(
            self.root,
            text="SELECT FIT TYPE:",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',  # Bright red color
            bg='black'  # Dark background to contrast with text
        )
        fit_type_label.place(relx=0.5, rely=self.start_y, anchor=tk.CENTER)

        # Define button style
        button_style = {
            'font': ('Arial', 12, 'bold'),
            'bg': '#cc0000',  # Red background
            'fg': 'white',
            'activebackground': '#990000',
            'activeforeground': 'white',
            'padx': 20,
            'pady': 5,
            'relief': tk.RAISED,
            'bd': 3,
            'width': 15
        }

        # Polynomial fit button
        self.polynomial_button = tk.Button(
            self.root,
            text="Polynomial",
            command=lambda: self.select_fit_type("Polynomial"),
            **button_style
        )
        self.polynomial_button.place(relx=0.35, rely=self.start_y + self.spacing, anchor=tk.CENTER)

        # Exponential fit button
        self.exponential_button = tk.Button(
            self.root,
            text="Exponential",
            command=lambda: self.select_fit_type("Exponential"),
            **button_style
        )
        self.exponential_button.place(relx=0.65, rely=self.start_y + self.spacing, anchor=tk.CENTER)

        # Store the currently selected fit type
        self.fit_type = "Polynomial"  # Default to Polynomial

        # Polynomial degree (only visible for polynomial fit)
        self.degree_label = tk.Label(
            self.root,
            text="POLYNOMIAL DEGREE:",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'
        )
        self.degree_label.place(relx=0.5, rely=self.start_y + 2*self.spacing, anchor=tk.CENTER)

        # Degree buttons container frame
        self.degree_frame = tk.Frame(self.root, bg='black')
        self.degree_frame.place(relx=0.5, rely=self.start_y + 3*self.spacing, anchor=tk.CENTER)

        # Create buttons for each degree
        self.degree_var = tk.StringVar(value="2")  # Default to degree 2
        self.degree_buttons = []

        for degree in range(1, 6):  # Degrees 1-5
            degree_button = tk.Button(
                self.degree_frame,
                text=str(degree),
                command=lambda d=degree: self.select_degree(d),
                font=('Arial', 12, 'bold'),
                bg='#cc0000',
                fg='white',
                activebackground='#990000',
                activeforeground='white',
                width=3,
                height=1,
                relief=tk.RAISED,
                bd=3
            )
            degree_button.pack(side=tk.LEFT, padx=10)
            self.degree_buttons.append(degree_button)

        # Highlight the default degree button
        self.highlight_selected_degree(2)

        # X values (comma-separated)
        x_values_label = tk.Label(
            self.root,
            text="X VALUES (comma-separated):",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'
        )
        x_values_label.place(relx=0.5, rely=self.start_y + 4*self.spacing, anchor=tk.CENTER)

        self.x_values_entry = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=40,
            bg='white'
        )
        self.x_values_entry.place(relx=0.5, rely=self.start_y + 5*self.spacing, anchor=tk.CENTER, width=500, height=40)

        # Y values (comma-separated)
        y_values_label = tk.Label(
            self.root,
            text="Y VALUES (comma-separated):",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'
        )
        y_values_label.place(relx=0.5, rely=self.start_y + 6*self.spacing, anchor=tk.CENTER)

        self.y_values_entry = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=40,
            bg='white'
        )
        self.y_values_entry.place(relx=0.5, rely=self.start_y + 7*self.spacing, anchor=tk.CENTER, width=500, height=40)

        # Optional X value to find Y(X)
        x_predict_label = tk.Label(
            self.root,
            text="OPTIONAL: ENTER X VALUE TO FIND Y(X):",
            font=('Arial', 16, 'bold'),
            fg='#ff0000',
            bg='black'
        )
        x_predict_label.place(relx=0.5, rely=self.start_y + 8*self.spacing, anchor=tk.CENTER)

        self.x_predict_entry = tk.Entry(
            self.root,
            font=('Arial', 12),
            bd=0,
            width=20,
            bg='white'
        )
        self.x_predict_entry.place(relx=0.5, rely=self.start_y + 9*self.spacing, anchor=tk.CENTER, width=200, height=40)


    def select_fit_type(self, fit_type):
        """Handle fit type selection"""
        self.fit_type = fit_type

        # Update button appearance
        if fit_type == "Polynomial":
            self.polynomial_button.config(bg='#990000', fg='white')  # Highlight selected
            self.exponential_button.config(bg='#cc0000', fg='white')  # Reset other

            # Show polynomial degree options
            self.degree_label.place(relx=0.5, rely=self.start_y + 2*self.spacing, anchor=tk.CENTER)
            self.degree_frame.place(relx=0.5, rely=self.start_y + 3*self.spacing, anchor=tk.CENTER)
        else:
            self.exponential_button.config(bg='#990000', fg='white')  # Highlight selected
            self.polynomial_button.config(bg='#cc0000', fg='white')  # Reset other

            # Hide polynomial degree options
            self.degree_label.place_forget()
            self.degree_frame.place_forget()

    def select_degree(self, degree):
        """Handle polynomial degree selection"""
        self.degree_var.set(str(degree))
        self.highlight_selected_degree(degree)

    def highlight_selected_degree(self, selected_degree):
        """Highlight the selected degree button"""
        for i, button in enumerate(self.degree_buttons):
            degree = i + 1
            if degree == selected_degree:
                button.config(bg='#990000', fg='white')  # Highlight selected
            else:
                button.config(bg='#cc0000', fg='white')  # Reset others



    def parse_values(self, value_str):
        """Parse comma-separated values into a list of floats"""
        try:
            values = [float(x.strip()) for x in value_str.split(',')]
            return values
        except ValueError:
            return None

    def fit_curve(self):
        """Validate inputs and perform curve fitting"""
        try:
            # Get input values
            x_values_str = self.x_values_entry.get()
            y_values_str = self.y_values_entry.get()
            fit_type = self.fit_type

            # Get optional x value for prediction
            x_predict_str = self.x_predict_entry.get().strip()
            x_predict = None
            if x_predict_str:
                try:
                    x_predict = float(x_predict_str)
                except ValueError:
                    messagebox.showerror("Input Error", "Invalid X value for prediction. Please enter a number.")
                    return

            # Parse values
            x_data = self.parse_values(x_values_str)
            y_data = self.parse_values(y_values_str)

            # Validate inputs
            if not x_data or not y_data:
                messagebox.showerror("Input Error", "Invalid X or Y values. Please enter comma-separated numbers.")
                return

            if len(x_data) != len(y_data):
                messagebox.showerror("Input Error", "X and Y must have the same number of values.")
                return

            if len(x_data) < 2:
                messagebox.showerror("Input Error", "At least two data points are required.")
                return

            # Perform curve fitting
            if fit_type == "Polynomial":
                degree = int(self.degree_var.get())
                if len(x_data) <= degree:
                    messagebox.showerror("Input Error", f"For a polynomial of degree {degree}, you need at least {degree+1} data points.")
                    return

                result = curve_fit(x_data, y_data, fit_type='polynomial', degree=degree)
                fit_type_str = f"Polynomial (degree {degree})"
            else:  # Exponential
                # Check for non-positive y values
                if any(y <= 0 for y in y_data):
                    messagebox.showerror("Input Error", "Exponential fit requires all Y values to be positive.")
                    return

                result = curve_fit(x_data, y_data, fit_type='exponential')
                if result is None:
                    messagebox.showerror("Fitting Error", "Failed to fit exponential curve to the data.")
                    return
                fit_type_str = "Exponential"

            # Calculate predicted y value if x_predict is provided
            y_predict = None
            if x_predict is not None:
                predict_func = result['predict_func']
                y_predict = predict_func(x_predict)

            # Show results
            self.show_results(x_data, y_data, result, fit_type_str, x_predict, y_predict)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def show_results(self, x_data, y_data, result, fit_type, x_predict=None, y_predict=None):
        """Display the results in a new window"""
        result_window = tk.Toplevel(self.root)
        result_window.title("Curve Fitting Results")

        # Set window to full screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        result_window.geometry(f"{screen_width}x{screen_height}")
        result_window.state('zoomed')  # Maximize the window

        # Load the background image for the results window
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
            bg_image = ImageTk.PhotoImage(pil_image)

            # Create a label to display the image as background
            bg_label = tk.Label(result_window, image=bg_image)
            bg_label.image = bg_image  # Keep a reference to prevent garbage collection
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            # Configure the result window background to black
            result_window.configure(bg="black")

            print(f"Successfully loaded background image for results window")
        except Exception as e:
            print(f"Error loading background image for results window: {e}")
            # If image loading fails, use a black background
            result_window.configure(bg="black")

        # Results title
        results_title = tk.Label(
            result_window,
            text="CURVE FITTING RESULTS",
            font=('Arial', 24, 'bold'),
            fg='#ff0000',  # Bright red color
            bg='black',  # Dark background
            padx=20,
            pady=10
        )
        results_title.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Fit type
        fit_type_label = tk.Label(
            result_window,
            text=f"Fit Type: {fit_type}",
            font=('Arial', 14, 'bold'),
            fg='#ff0000',
            bg='black'
        )
        fit_type_label.place(relx=0.5, rely=0.2, anchor=tk.CENTER)

        # Equation
        equation_str = result['equation']

        equation_label = tk.Label(
            result_window,
            text=equation_str,
            font=('Arial', 14),
            fg='#ff0000',
            bg='black',
            wraplength=700
        )
        equation_label.place(relx=0.5, rely=0.25, anchor=tk.CENTER)

        # R-squared
        r_squared_label = tk.Label(
            result_window,
            text=f"R² = {result['r_squared']:.6f}",
            font=('Arial', 14),
            fg='#ff0000',
            bg='black'
        )
        r_squared_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

        # Display predicted y value if provided
        if x_predict is not None and y_predict is not None:
            prediction_label = tk.Label(
                result_window,
                text=f"For x = {x_predict:.4f}, y = {y_predict:.6f}",
                font=('Arial', 14, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            prediction_label.place(relx=0.5, rely=0.35, anchor=tk.CENTER)

        # Create a frame for the plot
        plot_frame = tk.Frame(result_window, bg='black')
        plot_frame.place(relx=0.5, rely=0.55, anchor=tk.CENTER, width=int(screen_width*0.8), height=int(screen_height*0.4))

        # Create the plot
        fig, ax = plt.subplots(figsize=(int(screen_width/100), int(screen_height/150)))

        # Plot original data points
        ax.scatter(x_data, y_data, color='blue', label='Data Points')

        # Generate smooth curve for the fit
        x_smooth = np.linspace(min(x_data), max(x_data), 100)
        predict_func = result['predict_func']
        y_smooth = [predict_func(x) for x in x_smooth]

        # Plot the fitted curve
        ax.plot(x_smooth, y_smooth, color='red', label='Fitted Curve')

        # Mark the predicted point if provided
        if x_predict is not None and y_predict is not None:
            ax.scatter([x_predict], [y_predict], color='green', s=100, marker='*',
                      label=f'Predicted: ({x_predict:.4f}, {y_predict:.4f})')

        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_title('Curve Fitting Results')
        ax.legend()
        ax.grid(True)

        # Embed the plot in the Tkinter window
        canvas = FigureCanvasTkAgg(fig, master=plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Close button
        close_button = tk.Button(
            result_window,
            text="Close",
            command=result_window.destroy,
            font=('Arial', 12, 'bold'),
            bg='#cc0000',  # Red background
            fg='white',
            activebackground='#990000',
            activeforeground='white',
            padx=20,
            pady=5,
            relief=tk.RAISED,
            bd=3
        )
        close_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER, width=150, height=40)

    def back_to_welcome(self):
        """Return to the welcome window"""
        self.root.destroy()
        from gui.welcome_window import WelcomeWindow
        WelcomeWindow().run()

    def run(self):
        """Run the application"""
        self.root.mainloop()
