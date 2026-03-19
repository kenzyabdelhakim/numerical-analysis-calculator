import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import PhotoImage
from PIL import Image, ImageTk
import os

# Import windows here (not in __init__.py)
from gui.input_window import InputWindow
from gui.curve_fitting_window import CurveFittingWindow
# Import the input windows
# Note: These are imported here to avoid circular imports
# The input window files import WelcomeWindow

class WelcomeWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Numerical Methods Solver")

        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window size to full screen
        self.root.geometry(f"{screen_width}x{screen_height}")
        # Set window to maximized state for true full screen
        self.root.state('zoomed')

        # Configure with black background instead of white
        self.root.configure(bg="black")

        # Load the image
        try:
            # Try to load with PIL first (supports more formats)
            image_path = r"c:\Users\sapera\Downloads\dsads\Numerical Methods\pic\numericalpic.png"
            # Convert backslashes to forward slashes for better compatibility
            image_path = image_path.replace("\\", "/")

            # Try PIL first
            try:
                pil_image = Image.open(image_path)

                # Get window dimensions
                window_width = self.root.winfo_screenwidth()
                window_height = self.root.winfo_screenheight()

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

                print(f"Successfully loaded image with PIL from {image_path}")
            except Exception as pil_error:
                print(f"Error loading image with PIL: {pil_error}")
                # Fallback to Tkinter's PhotoImage
                self.bg_image = PhotoImage(file=image_path)
                print(f"Successfully loaded image with Tkinter PhotoImage")

            # Create a label to display the image
            self.image_label = tk.Label(self.root, image=self.bg_image)
            self.image_label.place(x=0, y=0, relwidth=1, relheight=1)

        except Exception as e:
            print(f"Error loading image: {e}")
            self.root.configure(bg="black")  # Fallback to black background
        # Styling
        style = ttk.Style()
        style.configure('TFrame', background='black')
        style.configure('TLabel', background='black', font=('Arial', 12))
        style.configure('TButton', font=('Arial', 10))
        style.configure('TCombobox', font=('Arial', 10))

        # Create buttons for each method
        # Define button style
        button_style = {
            'font': ('Arial', 12, 'bold'),
            'bg': '#cc0000',  # Red background like in the image
            'fg': 'white',    # White text
            'activebackground': '#990000',  # Darker red when clicked
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'bd': 2,
            'padx': 15,
            'pady': 8,
            'width': 22,
            'cursor': 'hand2'  # Hand cursor on hover
        }

        # Calculate positions for buttons - adjusted to be more centered on the page
        center_x = 0.5
        start_y = 0.20  # Move buttons a bit downward
        button_spacing = 0.06  # Increase spacing between buttons

        # 1. Bisection Method button
        bisection_button = tk.Button(
            self.root,
            text="Bisection Method",
            command=lambda: self.open_input_window("Bisection Method"),
            **button_style
        )
        bisection_button.place(relx=center_x, rely=start_y, anchor=tk.CENTER)

        # 2. False Position Method button
        false_position_button = tk.Button(
            self.root,
            text="False Position Method",
            command=lambda: self.open_input_window("False Position Method"),
            **button_style
        )
        false_position_button.place(relx=center_x, rely=start_y + button_spacing, anchor=tk.CENTER)

        # 3. Fixed Point Method button
        fixed_point_button = tk.Button(
            self.root,
            text="Fixed Point Method",
            command=lambda: self.open_input_window("Fixed Point Method"),
            **button_style
        )
        fixed_point_button.place(relx=center_x, rely=start_y + 2*button_spacing, anchor=tk.CENTER)

        # 4. Secant Method button
        secant_button = tk.Button(
            self.root,
            text="Secant Method",
            command=lambda: self.open_input_window("Secant Method"),
            **button_style
        )
        secant_button.place(relx=center_x, rely=start_y + 3*button_spacing, anchor=tk.CENTER)

        # 5. Halley's Method button
        halleys_button = tk.Button(
            self.root,
            text="Halley's Method",
            command=lambda: self.open_input_window("Halley's Method"),
            **button_style
        )
        halleys_button.place(relx=center_x, rely=start_y + 4*button_spacing, anchor=tk.CENTER)

        # 6. Aitken's Δ² Process button
        aitkens_button = tk.Button(
            self.root,
            text="Aitken's Δ² Process",
            command=lambda: self.open_input_window("Aitken's Δ² Process"),
            **button_style
        )
        aitkens_button.place(relx=center_x, rely=start_y + 5*button_spacing, anchor=tk.CENTER)

        # 7. Jacobi Method button
        jacobi_button = tk.Button(
            self.root,
            text="Jacobi Method",
            command=lambda: self.open_input_window("Jacobi Method"),
            **button_style
        )
        jacobi_button.place(relx=center_x, rely=start_y + 6*button_spacing, anchor=tk.CENTER)

        # 8. Gauss-Seidel Method button
        gauss_seidel_button = tk.Button(
            self.root,
            text="Gauss-Seidel Method",
            command=lambda: self.open_input_window("Gauss-Seidel Method"),
            **button_style
        )
        gauss_seidel_button.place(relx=center_x, rely=start_y + 7*button_spacing, anchor=tk.CENTER)

        # 9. Newton-Raphson System button
        newton_button = tk.Button(
            self.root,
            text="Newton-Raphson Method",
            command=lambda: self.open_input_window("Newton-Raphson Method"),
            **button_style
        )
        newton_button.place(relx=center_x, rely=start_y + 8*button_spacing, anchor=tk.CENTER)

        # 10. Curve Fitting button
        curve_fitting_button = tk.Button(
            self.root,
            text="Curve Fitting",
            command=self.open_curve_fitting_window,
            **button_style
        )
        curve_fitting_button.place(relx=center_x, rely=start_y + 9*button_spacing, anchor=tk.CENTER)

        # 11. Numerical Integration button
        integration_button = tk.Button(
            self.root,
            text="Numerical Integration",
            command=self.open_integration_menu,
            **button_style
        )
        integration_button.place(relx=center_x, rely=start_y + 10*button_spacing, anchor=tk.CENTER)

        # 12. Numerical Differentiation button
        differentiation_button = tk.Button(
            self.root,
            text="Numerical Differentiation",
            command=lambda: self.open_input_window("Numerical Differentiation"),
            **button_style
        )
        differentiation_button.place(relx=center_x, rely=start_y + 11*button_spacing, anchor=tk.CENTER)

        # 13. Interpolation button
        interpolation_button = tk.Button(
            self.root,
            text="Interpolation",
            command=lambda: self.open_input_window("Interpolation"),
            **button_style
        )
        interpolation_button.place(relx=center_x, rely=start_y + 12*button_spacing, anchor=tk.CENTER)

        # 14. IVP Methods button
        ivp_button = tk.Button(
            self.root,
            text="IVP Methods",
            command=lambda: self.open_input_window("IVP Methods"),
            **button_style
        )
        ivp_button.place(relx=center_x, rely=start_y + 13*button_spacing, anchor=tk.CENTER)

    def open_input_window(self, selected_method):
        """Open the input window for the selected method"""
        self.root.destroy()
        InputWindow(selected_method)

    def open_curve_fitting_window(self):
        """Open the curve fitting window"""
        self.root.destroy()
        curve_fitting = CurveFittingWindow()
        curve_fitting.run()

    def open_integration_menu(self):
        """Open a submenu for selecting numerical integration methods"""
        # Create a new toplevel window for the integration menu
        integration_window = tk.Toplevel(self.root)
        integration_window.title("Numerical Integration Methods")

        # Set window to full screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        integration_window.geometry(f"{screen_width}x{screen_height}")
        integration_window.state('zoomed')  # Maximize the window

        integration_window.transient(self.root)  # Make it a child of the main window
        integration_window.grab_set()  # Make it modal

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
            bg_label = tk.Label(integration_window, image=bg_image)
            bg_label.image = bg_image  # Keep a reference to prevent garbage collection
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Error loading background image: {e}")
            integration_window.configure(bg="black")

        # Title
        title_label = tk.Label(
            integration_window,
            text="SELECT A METHOD",
            font=('Arial', 18, 'bold'),
            fg='#ff0000',
            bg='black',
            padx=20,
            pady=10
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Define button style
        button_style = {
            'font': ('Arial', 12, 'bold'),
            'bg': '#cc0000',  # Red background
            'fg': 'white',    # White text
            'activebackground': '#990000',  # Darker red when clicked
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'bd': 2,
            'padx': 20,
            'pady': 10,
            'width': 25,
            'cursor': 'hand2'  # Hand cursor on hover
        }

        # Calculate positions for buttons
        center_x = 0.5
        start_y = 0.3

        # Trapezoidal Rule button
        trapezoidal_button = tk.Button(
            integration_window,
            text="Trapezoidal Rule",
            command=lambda: self.open_integration_method("Trapezoidal Rule", integration_window),
            **button_style
        )
        trapezoidal_button.place(relx=center_x, rely=start_y, anchor=tk.CENTER)

        # Simpson's Rule button
        simpson_button = tk.Button(
            integration_window,
            text="Simpson's Rule",
            command=lambda: self.open_integration_method("Simpson's Rule", integration_window),
            **button_style
        )
        simpson_button.place(relx=center_x, rely=start_y + 0.15, anchor=tk.CENTER)

        # Romberg Integration button
        romberg_button = tk.Button(
            integration_window,
            text="Romberg Integration",
            command=lambda: self.open_integration_method("Romberg Integration", integration_window),
            **button_style
        )
        romberg_button.place(relx=center_x, rely=start_y + 0.30, anchor=tk.CENTER)

        # Gaussian Quadrature button
        gaussian_button = tk.Button(
            integration_window,
            text="Gaussian Quadrature",
            command=lambda: self.open_integration_method("Gaussian Quadrature", integration_window),
            **button_style
        )
        gaussian_button.place(relx=center_x, rely=start_y + 0.45, anchor=tk.CENTER)

        # Back button
        back_button = tk.Button(
            integration_window,
            text="Back",
            command=integration_window.destroy,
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
        back_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER, width=100, height=30)

    def open_integration_method(self, method, submenu_window):
        """Open the selected integration method from the submenu"""
        submenu_window.destroy()  # Close the submenu
        self.root.destroy()       # Close the main window

        # Import here to avoid circular imports
        from gui.integration_input_window import IntegrationInputWindow

        # Create a new input window for the integration method
        integration_input = IntegrationInputWindow(method)
        integration_input.run()  # Call the run method to start the mainloop

    def run(self):
        """Start the main event loop."""
        self.root.mainloop()

