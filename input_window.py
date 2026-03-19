import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from PIL import Image, ImageTk

# Import methods directly (not using relative imports)
from methods.bisection import bisection
from methods.false_position import false_position
from methods.fixed_point import fixed_point
from methods.secant import secant
from methods.halleys import halleys_method
from methods.aitken import aitkens_delta2
from methods.jacobi import jacobi_method
from methods.gauss_seidel import gauss_seidel_method
from methods.newton_raphson_system import newton_raphson_system, newton_raphson_simple

from utils.parser import parse_function
from utils.validator import validate_inputs


class InputWindow:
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

        # Load the background image
        try:
            # Try to load with PIL (supports more formats)
            image_path = r"c:/Users/sapera/Downloads/dsads/Numerical Methods/pic/back.png"
            # Convert backslashes to forward slashes for better compatibility
            image_path = image_path.replace("\\", "/")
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

            # Create a label to display the image as background
            self.bg_label = tk.Label(self.root, image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            print(f"Successfully loaded background image from {image_path}")
        except Exception as e:
            print(f"Error loading background image: {e}")
            # If image loading fails, use a black background
            self.root.configure(bg="black")

        # No frames - place elements directly on background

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
        solve_button.place(relx=0.5, rely=0.75, anchor=tk.CENTER, width=200, height=50)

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

        # Common fields - but we'll skip them for methods that handle their own UI completely
        # Skip common fields for methods that will create their own complete interfaces
        if self.method not in ["Fixed Point Method", "Secant Method"]:
            # Function f(x) - not needed for some methods
            if self.method not in ["Aitken's Δ² Process"]:
                function_label = tk.Label(
                    self.root,
                    text="FUNCTION f(x) :",  # Function to find roots of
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
                bg='white'
            )
            self.entries['max_iter'].insert(0, "100")
            self.entries['max_iter'].place(relx=0.27, rely=start_y + field_count*spacing,
                                          anchor=tk.W, width=300, height=40)
            field_count += 1

        # Method-specific fields
        if self.method in ["Bisection Method", "False Position Method"]:
            # Left endpoint (a)
            a_label = tk.Label(
                self.root,
                text="LEFT ENDPOINT (a) :",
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
                bg='white'
            )
            self.entries['a'].place(relx=0.27, rely=start_y + field_count*spacing,
                                   anchor=tk.W, width=300, height=40)
            field_count += 1

            # Right endpoint (b)
            b_label = tk.Label(
                self.root,
                text="RIGHT ENDPOINT (b) :",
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
                bg='white'
            )
            self.entries['b'].place(relx=0.27, rely=start_y + field_count*spacing,
                                   anchor=tk.W, width=300, height=40)

        elif self.method == "Fixed Point Method":
            # Clear all entries that might have been added by common fields
            self.entries = {}
            field_count = 0
            
            # Function f(x) for Fixed Point
            fx_label = tk.Label(
                self.root,
                text="FUNCTION f(x) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            fx_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['function'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['function'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # Tolerance
            tolerance_label = tk.Label(
                self.root,
                text="TOLERANCE :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            tolerance_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['tolerance'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['tolerance'].insert(0, "1e-6")
            self.entries['tolerance'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # Max iterations
            max_iter_label = tk.Label(
                self.root,
                text="MAX ITERATIONS :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            max_iter_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['max_iter'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['max_iter'].insert(0, "100")
            self.entries['max_iter'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # Function g(x) for fixed point
            gx_label = tk.Label(
                self.root,
                text="FUNCTION g(x) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            gx_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['gx'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['gx'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1

            # Initial guess (x0)
            x0_label = tk.Label(
                self.root,
                text="INITIAL GUESS (x0) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1
            
        elif self.method == "Aitken's Δ² Process":
            # Function g(x) for Aitken's
            gx_label = tk.Label(
                self.root,
                text="FUNCTION g(x) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            gx_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['gx'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['gx'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1

            # Initial guess (x0)
            x0_label = tk.Label(
                self.root,
                text="INITIAL GUESS (x0) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1

        elif self.method == "Halley's Method":
            # Initial guess (x0)
            x0_label = tk.Label(
                self.root,
                text="INITIAL GUESS (x0) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1

        elif self.method == "Secant Method":
            # Clear all entries that might have been added by common fields
            self.entries = {}
            field_count = 0
            
            # Function f(x) - displayed at the top
            function_label = tk.Label(
                self.root,
                text="FUNCTION f(x) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            function_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['function'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['function'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # Max iterations
            max_iter_label = tk.Label(
                self.root,
                text="MAX ITERATIONS :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            max_iter_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['max_iter'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['max_iter'].insert(0, "100")
            self.entries['max_iter'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # Tolerance
            tolerance_label = tk.Label(
                self.root,
                text="TOLERANCE :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            tolerance_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['tolerance'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['tolerance'].insert(0, "1e-6")
            self.entries['tolerance'].place(relx=0.27, rely=start_y + field_count*spacing,
                                         anchor=tk.W, width=300, height=40)
            field_count += 1
            
            # First initial guess (x0)
            x0_label = tk.Label(
                self.root,
                text="FIRST GUESS (x0) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            field_count += 1

            # Second initial guess (x1)
            x1_label = tk.Label(
                self.root,
                text="SECOND GUESS (x1) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            x1_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x1'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x1'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)

        elif self.method in ["Jacobi Method", "Gauss-Seidel Method"]:
            # Matrix A
            a_label = tk.Label(
                self.root,
                text="MATRIX A :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            a_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['A'] = tk.Text(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                height=5,
                bg='white'
            )
            self.entries['A'].insert(tk.END, "[[4, -1, 0], [-1, 4, -1], [0, -1, 4]]")  # Example
            self.entries['A'].place(relx=0.27, rely=start_y + field_count*spacing,
                                   anchor=tk.NW, width=300, height=100)
            field_count += 3  # Adjust for the text area height

            # Vector b
            b_label = tk.Label(
                self.root,
                text="VECTOR b :",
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
                bg='white'
            )
            self.entries['b'].insert(0, "[1, 2, 3]")  # Example
            self.entries['b'].place(relx=0.27, rely=start_y + field_count*spacing,
                                   anchor=tk.W, width=300, height=40)
            field_count += 1

            # Initial guess (optional)
            x0_label = tk.Label(
                self.root,
                text="INITIAL GUESS (optional) :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'  # Dark background to contrast with text
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].insert(0, "[1, 1, 1]")  # Changed from [0, 0, 0] to get more interesting iterations
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)

        elif self.method == "Newton-Raphson Method":
            # Clear all entries that might have been added by common fields
            self.entries = {}
            field_count = 0
            
            # Title styling to match the image
            method_title = tk.Label(
                self.root,
                text="NEWTON-RAPHSON SYSTEM",
                font=('Arial', 24, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            method_title.place(relx=0.5, rely=0.15, anchor=tk.CENTER)
            
            # System of equations
            system_label = tk.Label(
                self.root,
                text="SYSTEM EQUATIONS :",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            system_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)
            
            system_help = tk.Label(
                self.root,
                text="(Enter each equation on a separate line in the format shown in examples below)",
                font=('Arial', 10),
                fg='white',
                bg='black'
            )
            system_help.place(relx=0.27, rely=start_y + field_count*spacing - 0.02, anchor=tk.SW)

            self.entries['system'] = tk.Text(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                height=5,
                bg='white'
            )
            self.entries['system'].insert(tk.END, "3x1-cos(x2x3)-0.5\n4(x1)^2-625(x2)^2+2x2-1\nexp(-x1x2)+20x3+10(3.14159265359)-3/3")  # Example matching the image
            self.entries['system'].place(relx=0.27, rely=start_y + field_count*spacing,
                                        anchor=tk.NW, width=300, height=100)
            field_count += 3
            
            # Format examples
            format_label = tk.Label(
                self.root,
                text="Supported formats:",
                font=('Arial', 12, 'bold'),
                fg='yellow',
                bg='black'
            )
            format_label.place(relx=0.27, rely=start_y + field_count*spacing, anchor=tk.W)
            field_count += 0.5
            
            examples = [
                "3x1-cos(x2x3)-0.5",
                "x1^2+x2^2-1",
                "exp(-x1x2)+20x3",
                "sin(x1)+x2*x3"
            ]
            
            for i, example in enumerate(examples):
                example_label = tk.Label(
                    self.root,
                    text=f"• {example}",
                    font=('Arial', 10),
                    fg='white',
                    bg='black'
                )
                example_label.place(relx=0.27, rely=start_y + (field_count+i*0.4)*spacing, anchor=tk.W)
            
            field_count += len(examples) * 0.4 + 0.5
            
            # Initial guess
            x0_label = tk.Label(
                self.root,
                text="INITIAL GUESS x0:",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            x0_label.place(relx=0.25, rely=start_y + field_count*spacing, anchor=tk.E)

            self.entries['x0'] = tk.Entry(
                self.root,
                font=('Arial', 12),
                bd=0,
                width=25,
                bg='white'
            )
            self.entries['x0'].insert(0, "[1, 1, 1]")  # Changed from [0, 0, 0] to get more interesting iterations
            self.entries['x0'].place(relx=0.27, rely=start_y + field_count*spacing,
                                    anchor=tk.W, width=300, height=40)
            
            # Add note about proper format
            x0_help = tk.Label(
                self.root,
                text="(Enter as a list: [x1, x2, x3, ...] with the same number of elements as equations)",
                font=('Arial', 10),
                fg='white',
                bg='black'
            )
            x0_help.place(relx=0.27, rely=start_y + field_count*spacing + 0.02, anchor=tk.NW)
            field_count += 1
            
            # Add Newton-Raphson formula explanation
            formula_label = tk.Label(
                self.root,
                text="Starting with x₀:",
                font=('Arial', 12, 'bold'),
                fg='white',
                bg='black'
            )
            formula_label.place(relx=0.6, rely=start_y + 1*spacing, anchor=tk.W)
            
            # Display the formula in a clear way
            formula_text = tk.Label(
                self.root,
                text="xₖ₊₁ = xₖ - [F(xₖ)(DF(xₖ))⁻¹]",
                font=('Arial', 14, 'italic'),
                fg='#88ffff',  # Light blue
                bg='black'
            )
            formula_text.place(relx=0.6, rely=start_y + 2*spacing, anchor=tk.W)
            
            # Explanation of the formula
            explanation_label = tk.Label(
                self.root,
                text="Where F(x) is the system of equations and DF(x) is the Jacobian matrix",
                font=('Arial', 10),
                fg='white',
                bg='black'
            )
            explanation_label.place(relx=0.6, rely=start_y + 3*spacing, anchor=tk.W)

            # Add note about automatic differentiation
            auto_diff_label = tk.Label(
                self.root,
                text="Note: Jacobian matrix will be calculated automatically",
                font=('Arial', 10, 'bold'),
                fg='yellow',
                bg='black'
            )
            auto_diff_label.place(relx=0.6, rely=start_y + 4*spacing, anchor=tk.W)
            
            # Add warning about parser limitations
            parsing_warning = tk.Label(
                self.root,
                text="Important: Use explicit multiplication (*) for complex expressions",
                font=('Arial', 10),
                fg='orange',
                bg='black'
            )
            parsing_warning.place(relx=0.6, rely=start_y + 5*spacing, anchor=tk.W)

    def solve(self):
        """Validate inputs and solve using the selected method."""
        try:
            # Get all input values
            inputs = {}
            for key, entry in self.entries.items():
                # Handle Text widgets specially
                if isinstance(entry, tk.Text):
                    inputs[key] = entry.get("1.0", tk.END)
                else:
                    inputs[key] = entry.get()

            # Add fixed values for methods that need them but don't have UI fields
            if self.method == "Newton-Raphson Method":
                inputs['tolerance'] = "1e-6"  # Fixed tolerance value
                inputs['max_iter'] = "100"    # Fixed max_iter value
            else:
                # Add fixed tolerance value for other methods
                inputs['tolerance'] = "1e-6"  # Fixed tolerance value

            # Validate inputs
            validated = validate_inputs(self.method, inputs)
            if not validated['valid']:
                messagebox.showerror("Input Error", validated['message'])
                return

            # Prepare method-specific arguments
            if self.method in ["Bisection Method", "False Position Method"]:
                method_args = {'f_str': validated['function'], 'a': validated['a'], 'b': validated['b'],
                              'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Fixed Point Method":
                # For the Fixed Point method, we now have both f(x) and g(x)
                # but the fixed_point function only takes the g(x) function
                method_args = {'f_str': validated['gx'], 'x0': validated['x0'],
                              'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Secant Method":
                method_args = {'f_str': validated['function'], 'x0': validated['x0'], 'x1': validated['x1'],
                              'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Halley's Method":
                method_args = {'f_str': validated['function'], 'x0': validated['x0'],
                              'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Aitken's Δ² Process":
                method_args = {'f_str': validated['gx'], 'x0': validated['x0'],
                              'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Jacobi Method" or self.method == "Gauss-Seidel Method":
                import numpy as np
                import ast
                # Parse matrix A and vector b
                A = np.array(ast.literal_eval(validated['A']), dtype=float)
                b = np.array(ast.literal_eval(validated['b']), dtype=float)

                # Check if x0 is provided
                if validated.get('x0') and validated['x0'].strip():
                    x0 = np.array(ast.literal_eval(validated['x0']), dtype=float)
                    method_args = {'A': A, 'b': b, 'x0': x0,
                                  'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
                else:
                    method_args = {'A': A, 'b': b,
                                  'tol': validated['tolerance'], 'max_iter': validated['max_iter']}
            elif self.method == "Newton-Raphson Method":
                import ast
                # Parse system equations - get directly from validated inputs
                system_text = validated.get('system', '')
                F_strs = system_text.strip().split('\n')
                
                # Check if all equations are empty or just zero
                non_trivial = False
                for eq in F_strs:
                    if eq.strip() and eq.strip() != "0" and eq.strip() != "0.0":
                        non_trivial = True
                        break
                
                if not non_trivial:
                    messagebox.showerror("Input Error", "System equations appear to be empty or trivial (all zeros). Please enter valid equations.")
                    return
                
                # Print the system for debugging
                print("System equations:")
                for i, eq in enumerate(F_strs):
                    print(f"Equation {i+1}: {eq}")
                
                x0 = ast.literal_eval(validated['x0'])
                
                # Print the initial guess for debugging
                print(f"Initial guess: {x0}")
                
                from methods.newton_raphson_system import auto_newton_raphson_system
                result = auto_newton_raphson_system(F_strs, x0, 
                                                   tol=float(validated['tolerance']), 
                                                   max_iter=int(validated['max_iter']))
                
                # Show results
                self.show_results(result)
                return  # Return early as we've already handled this method

            # Call the appropriate method
            try:
                if self.method == "Bisection Method":
                    result = bisection(**method_args)
                    if not result['success'] and result['message'] != f"Maximum iterations ({method_args['max_iter']}) reached.":
                        messagebox.showerror("Method Error", result['message'])
                        return
                elif self.method == "False Position Method":
                    result = false_position(**method_args)
                elif self.method == "Fixed Point Method":
                    result = fixed_point(**method_args)
                elif self.method == "Secant Method":
                    result = secant(**method_args)
                elif self.method == "Halley's Method":
                    result = halleys_method(**method_args)
                elif self.method == "Aitken's Δ² Process":
                    result = aitkens_delta2(**method_args)
                elif self.method == "Jacobi Method":
                    result = jacobi_method(**method_args)
                elif self.method == "Gauss-Seidel Method":
                    result = gauss_seidel_method(**method_args)
                else:
                    messagebox.showerror("Method Error", f"Method '{self.method}' not implemented.")
                    return
            except Exception as e:
                messagebox.showerror("Calculation Error", f"Error in calculation: {str(e)}")
                return

            # Show results
            self.show_results(result)

        except Exception as e:
            # Don't treat "converged" as an error
            if str(e) == "converged":
                messagebox.showinfo("Success", "The method has successfully converged to a solution.")
            else:
                messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def show_results(self, result):
        """Display the results in a new window."""
        result_window = tk.Toplevel(self.root)
        result_window.title("Results")

        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window size to full screen
        result_window.geometry(f"{screen_width}x{screen_height}")
        # Set window to maximized state for true full screen
        result_window.state('zoomed')

        # Load the background image for the results window
        try:
            # Try to load with PIL (supports more formats)
            image_path = r"c:/Users/sapera/Downloads/dsads/Numerical Methods/pic/back.png"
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

            print(f"Successfully loaded background image for results window")
        except Exception as e:
            print(f"Error loading background image for results window: {e}")
            # If image loading fails, use a black background
            result_window.configure(bg="black")

        # Set the background to white
        result_window.configure(bg="white")

        # Results title
        results_title = tk.Label(
            result_window,
            text="Results",
            font=('Arial', 24, 'bold'),
            fg='black',
            bg='white'
        )
        results_title.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Create a container for results (not visible, just for organization)
        results_container = tk.Frame(result_window, bg='white')
        results_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=750, height=450)

        # Check if this is a matrix method result
        if self.method == "Gauss Elimination":
            # Display solution vector
            solution_label = tk.Label(
                result_window,
                text="Solution Vector:",
                font=('Arial', 16, 'bold'),
                fg='#ff0000',
                bg='black'
            )
            solution_label.place(relx=0.5, rely=0.2, anchor=tk.CENTER)

            # Create a frame for the solution vector
            solution_frame = tk.Frame(result_window, bg='white')
            solution_frame.place(relx=0.5, rely=0.3, anchor=tk.CENTER, width=600, height=100)

            # Display the solution vector in a formatted way
            solution_text = scrolledtext.ScrolledText(solution_frame, wrap=tk.WORD, width=70, height=5)
            solution_text.pack(fill=tk.BOTH, expand=True)

            solution = result['solution']
            if solution:
                solution_str = "x = ["
                for i, val in enumerate(solution):
                    solution_str += f"x{i+1} = {val:.6f}, "
                solution_str = solution_str[:-2] + "]"
                solution_text.insert(tk.END, solution_str)
            else:
                solution_text.insert(tk.END, "No solution found: " + result.get('error', 'Unknown error'))

            solution_text.configure(state='disabled')  # Make read-only

            # If steps are available, show them
            if 'steps' in result:
                # Create a frame for the steps
                steps_label = tk.Label(
                    result_window,
                    text="Elimination Steps:",
                    font=('Arial', 16, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                steps_label.place(relx=0.5, rely=0.45, anchor=tk.CENTER)

                steps_frame = tk.Frame(result_window, bg='black')
                steps_frame.place(relx=0.5, rely=0.65, anchor=tk.CENTER, width=700, height=250)

                # Add scrollbar
                scrollbar_y = ttk.Scrollbar(steps_frame)
                scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

                # Create text widget for steps
                steps_text = scrolledtext.ScrolledText(steps_frame, wrap=tk.WORD, width=80, height=15,
                                                     yscrollcommand=scrollbar_y.set,
                                                     bg='black', fg='white')
                steps_text.pack(fill=tk.BOTH, expand=True)

                # Configure scrollbar
                scrollbar_y.config(command=steps_text.yview)

                # Add steps
                for i, step in enumerate(result['steps']):
                    steps_text.insert(tk.END, f"Step {i+1}:\n")
                    steps_text.insert(tk.END, str(step) + "\n\n")

                steps_text.configure(state='disabled')  # Make read-only

            return

        elif self.method in ["Jacobi Method", "Gauss-Seidel Method"]:
            # Check if converged
            if result['converged']:
                # Solution vector
                solution_label = tk.Label(
                    result_window,
                    text="Solution Vector:",
                    font=('Arial', 16, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                solution_label.place(relx=0.5, rely=0.2, anchor=tk.CENTER)

                # Create a frame for the solution vector
                solution_frame = tk.Frame(result_window, bg='black')
                solution_frame.place(relx=0.5, rely=0.3, anchor=tk.CENTER, width=600, height=100)

                # Display the solution vector in a formatted way
                solution_text = scrolledtext.ScrolledText(solution_frame, wrap=tk.WORD, width=70, height=5,
                                                        bg='black', fg='white')
                solution_text.pack(fill=tk.BOTH, expand=True)

                solution = result['solution']
                solution_str = "x = ["
                for i, val in enumerate(solution):
                    solution_str += f"x{i+1} = {val:.6f}, "
                solution_str = solution_str[:-2] + "]"
                solution_text.insert(tk.END, solution_str)
                solution_text.insert(tk.END, f"\n\nIterations: {result['iterations']}")
                solution_text.insert(tk.END, f"\nFinal Error: {result['error']:.6e}")

                solution_text.configure(state='disabled')  # Make read-only

                # Show convergence history
                if 'history' in result:
                    # Create a frame for the history
                    history_label = tk.Label(
                        result_window,
                        text="Convergence History:",
                        font=('Arial', 16, 'bold'),
                        fg='#ff0000',
                        bg='black'
                    )
                    history_label.place(relx=0.5, rely=0.45, anchor=tk.CENTER)

                    history_frame = tk.Frame(result_window, bg='black')
                    history_frame.place(relx=0.5, rely=0.65, anchor=tk.CENTER, width=700, height=250)

                    # Add scrollbar
                    scrollbar_y = ttk.Scrollbar(history_frame)
                    scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

                    scrollbar_x = ttk.Scrollbar(history_frame, orient=tk.HORIZONTAL)
                    scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

                    # Configure style for dark treeview
                    style = ttk.Style()
                    style.configure("Treeview",
                                   background="black",
                                   foreground="white",
                                   fieldbackground="black")
                    style.configure("Treeview.Heading",
                                   background="black",
                                   foreground="white")

                    # Create Treeview for iterations table
                    columns = ['Iteration', 'Error']
                    tree = ttk.Treeview(history_frame, columns=columns, show='headings',
                                       yscrollcommand=scrollbar_y.set,
                                       xscrollcommand=scrollbar_x.set,
                                       style="Treeview")

                    # Configure scrollbars
                    scrollbar_y.config(command=tree.yview)
                    scrollbar_x.config(command=tree.xview)

                    # Set column headings
                    for col in columns:
                        tree.heading(col, text=col)
                        tree.column(col, width=100)

                    # Add data rows
                    for i, data in enumerate(result['history']):
                        values = [data['iteration'], f"{data['error']:.6e}"]
                        tree.insert('', tk.END, values=values)

                    tree.pack(fill=tk.BOTH, expand=True)


            else:
                # Error message
                error_title = tk.Label(
                    result_window,
                    text="Method failed to converge",
                    font=('Arial', 16, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                error_title.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

                error_msg = tk.Label(
                    result_window,
                    text=result.get('message', 'Unknown error'),
                    font=('Arial', 14),
                    fg='#ff0000',
                    bg='black'
                )
                error_msg.place(relx=0.5, rely=0.4, anchor=tk.CENTER)

            return

        # For root-finding methods
        if 'success' in result and result['success']:
            # Root information with black text on white background (as in your image)
            # Check if result has 'root' or 'limit' key (Aitken's method uses 'limit')
            root_value = result.get('root', result.get('limit'))
            root_label = tk.Label(
                result_window,
                text=f"Root found: {root_value:.8f}",
                font=('Arial', 14),
                fg='black',
                bg='white'
            )
            root_label.place(relx=0.5, rely=0.2, anchor=tk.CENTER)

            iter_label = tk.Label(
                result_window,
                text=f"Iterations: {result['iterations']}",
                font=('Arial', 14),
                fg='black',
                bg='white'
            )
            iter_label.place(relx=0.5, rely=0.25, anchor=tk.CENTER)

            error_label = tk.Label(
                result_window,
                text=f"Error: {result['error']:.2e}",
                font=('Arial', 14),
                fg='black',
                bg='white'
            )
            error_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)

            # Add "Iteration Details:" label
            details_label = tk.Label(
                result_window,
                text="Iteration Details:",
                font=('Arial', 14, 'bold'),
                fg='black',
                bg='white'
            )
            details_label.place(relx=0.5, rely=0.35, anchor=tk.CENTER)

            # Create a frame for the table
            table_frame = tk.Frame(result_window, bg='white')  # White background
            table_frame.place(relx=0.5, rely=0.55, anchor=tk.CENTER, width=900, height=250)

            # Add scrollbar
            scrollbar_y = ttk.Scrollbar(table_frame)
            scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

            scrollbar_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
            scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

            # Configure style for light treeview (white background with black text)
            style = ttk.Style()
            style.configure("Treeview",
                           background="white",
                           foreground="black",
                           fieldbackground="white")
            style.configure("Treeview.Heading",
                           background="white",
                           foreground="black",
                           font=('Arial', 10, 'bold'))

            # Create Treeview for iterations table
            columns = ['Iteration']
            if self.method in ["Bisection Method", "False Position Method"]:
                columns.extend(['a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', 'error'])
            else:
                # For other methods, use the dynamic column detection
                for key in result['iterations_data'][0].keys():
                    columns.append(key)

            tree = ttk.Treeview(table_frame, columns=columns, show='headings',
                               yscrollcommand=scrollbar_y.set,
                               xscrollcommand=scrollbar_x.set,
                               style="Treeview")

            # Configure scrollbars
            scrollbar_y.config(command=tree.yview)
            scrollbar_x.config(command=tree.xview)

            # Set column headings
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=100)

            # Add data rows
            for i, data in enumerate(result['iterations_data']):
                values = [i+1]  # Start with iteration number

                # Format each value appropriately
                for col in columns[1:]:
                    value = data.get(col)
                    if isinstance(value, (int, float)):
                        formatted_value = f"{value:.8f}"
                    else:
                        formatted_value = str(value)
                    values.append(formatted_value)

                tree.insert('', tk.END, values=values)

            tree.pack(fill=tk.BOTH, expand=True)

            # Show all iterations button - styled like the welcome page buttons
            all_iter_button = tk.Button(
                result_window,
                text="Show All Iterations",
                command=lambda: self.show_all_iterations(result),
                font=('Arial', 12, 'bold'),
                bg='#cc0000',  # Red background
                fg='black',
                activebackground='#990000',
                activeforeground='black',
                padx=10,
                pady=5,
                relief=tk.RAISED,
                bd=3
            )
            all_iter_button.place(relx=0.3, rely=0.85, anchor=tk.CENTER, width=200, height=40)


        else:
            # Display solution vector if converged
            if result['converged']:
                # Title
                solution_title = tk.Label(
                    result_window,
                    text="NEWTON-RAPHSON SYSTEM SOLUTION",
                    font=('Arial', 20, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                solution_title.place(relx=0.5, rely=0.1, anchor=tk.CENTER)
                
                # Formula display
                formula_label = tk.Label(
                    result_window,
                    text=result.get('formula', "Newton-Raphson Method: xₖ₊₁ = xₖ - [F(xₖ)(DF(xₖ))⁻¹]"),
                    font=('Arial', 14, 'italic'),
                    fg='#88ffff',  # Light blue
                    bg='black'
                )
                formula_label.place(relx=0.5, rely=0.15, anchor=tk.CENTER)
                
                # Solution vector
                solution_label = tk.Label(
                    result_window,
                    text="Solution Vector:",
                    font=('Arial', 16, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                solution_label.place(relx=0.5, rely=0.2, anchor=tk.CENTER)
                
                # Create a frame for the solution vector
                solution_frame = tk.Frame(result_window, bg='white')
                solution_frame.place(relx=0.5, rely=0.25, anchor=tk.CENTER, width=600, height=50)
                
                # Display the solution vector in a formatted way
                solution_text = tk.Label(
                    solution_frame, 
                    text="", 
                    font=('Arial', 14),
                    bg='white'
                )
                solution_text.pack(fill=tk.BOTH, expand=True)
                
                solution = result['solution']
                solution_str = "x = ["
                for i, val in enumerate(solution):
                    solution_str += f"x{i+1} = {val:.6f}, "
                solution_str = solution_str[:-2] + "]"
                solution_text.config(text=solution_str)
                
                # Show iteration details
                iterations_label = tk.Label(
                    result_window,
                    text=f"Converged in {result['iterations']} iterations with error {result['error']:.6e}",
                    font=('Arial', 14),
                    fg='white',
                    bg='black'
                )
                iterations_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)
                
                # Show residual if available
                if 'residual' in result:
                    residual_label = tk.Label(
                        result_window,
                        text=f"Residual: {result['residual']:.6e}",
                        font=('Arial', 14),
                        fg='yellow',
                        bg='black'
                    )
                    residual_label.place(relx=0.5, rely=0.35, anchor=tk.CENTER)
                
                # Show all iterations in a table
                self.show_all_iterations(result)
            else:
                # Method failed to converge
                error_label = tk.Label(
                    result_window,
                    text=f"Method Failed: {result['message']}",
                    font=('Arial', 16, 'bold'),
                    fg='#ff0000',
                    bg='black'
                )
                error_label.place(relx=0.5, rely=0.3, anchor=tk.CENTER)
                
                # If there's a partial solution, show it
                if result.get('solution'):
                    solution = result['solution']
                    solution_str = "Partial Solution: ["
                    for i, val in enumerate(solution):
                        solution_str += f"x{i+1} = {val:.6f}, "
                    solution_str = solution_str[:-2] + "]"
                    
                    solution_label = tk.Label(
                        result_window,
                        text=solution_str,
                        font=('Arial', 14),
                        fg='yellow',
                        bg='black'
                    )
                    solution_label.place(relx=0.5, rely=0.4, anchor=tk.CENTER)
                
                # Show hint for user
                hint_label = tk.Label(
                    result_window,
                    text="Try using a different initial guess vector closer to the solution.",
                    font=('Arial', 12),
                    fg='white',
                    bg='black'
                )
                hint_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Close button - styled to match the image
        close_button = tk.Button(
            result_window,
            text="Close",
            command=result_window.destroy,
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
        close_button.place(relx=0.5, rely=0.92, anchor=tk.CENTER, width=150, height=40)

    def get_iteration_columns(self, first_iteration):
        """Determine the columns for the iteration table based on method."""
        # Start with iteration number
        columns = ['Iteration']

        # Add all keys from the first iteration data
        for key in first_iteration.keys():
            columns.append(key)

        return columns

    def show_all_iterations(self, result):
        """Display all iterations in a detailed view."""
        # Create a new window
        all_iter_window = tk.Toplevel(self.root)
        all_iter_window.title("All Iterations")

        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window size to full screen
        all_iter_window.geometry(f"{screen_width}x{screen_height}")
        # Set window to maximized state for true full screen
        all_iter_window.state('zoomed')

        # Load the background image for the iterations window
        try:
            # Try to load with PIL (supports more formats)
            image_path = r"c:/Users/sapera/Downloads/dsads/Numerical Methods/pic/back.png"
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
            bg_label = tk.Label(all_iter_window, image=bg_image)
            bg_label.image = bg_image  # Keep a reference to prevent garbage collection
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            print(f"Successfully loaded background image for iterations window")
        except Exception as e:
            print(f"Error loading background image for iterations window: {e}")
            # If image loading fails, use a black background
            all_iter_window.configure(bg="black")

        # Title
        title_label = tk.Label(
            all_iter_window,
            text="ALL ITERATIONS",
            font=('Arial', 24, 'bold'),
            fg='#ff0000',  # Bright red color like in the image
            bg='black'  # Transparent background with alpha channel
        )
        title_label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

        # Create a frame for the text area
        text_frame = tk.Frame(all_iter_window, bg='black')  # Black background
        text_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, width=800, height=600)

        # Create a scrolled text widget with larger dimensions
        text_area = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, width=100, height=40,
                                             bg='black', fg='white', font=('Courier', 10))
        text_area.pack(fill=tk.BOTH, expand=True)

        # Insert iteration details
        iterations_data = result.get('iterations_data', [])

        # Add method information
        text_area.insert(tk.END, f"Method: {self.method}\n")
        text_area.insert(tk.END, f"Total Iterations: {result.get('iterations', 0)}\n")

        # For Newton-Raphson System, check for solution vector
        if self.method == "Newton-Raphson Method" and 'solution' in result:
            solution = result['solution']
            solution_str = "Final Solution: ["
            for i, val in enumerate(solution):
                solution_str += f"x{i+1} = {val:.6f}, "
            solution_str = solution_str[:-2] + "]\n"
            text_area.insert(tk.END, solution_str)
        # For other methods, check if result has 'root' or 'limit' key
        elif 'root' in result or 'limit' in result:
            root_value = result.get('root', result.get('limit'))
            text_area.insert(tk.END, f"Final {'Root' if 'root' in result else 'Limit'}: {root_value:.10f}\n")

        text_area.insert(tk.END, f"Final Error: {result.get('error', 'N/A')}\n")
        text_area.insert(tk.END, "=" * 80 + "\n\n")

        # Add all iterations with detailed information
        for i, data in enumerate(iterations_data):
            text_area.insert(tk.END, f"ITERATION {i}:\n")
            text_area.insert(tk.END, "-" * 80 + "\n")

            # Format the data in a more readable way
            if isinstance(data, dict):
                # Special handling for Newton-Raphson System
                if self.method == "Newton-Raphson Method":
                    # Format vector data more nicely
                    for key, value in data.items():
                        if isinstance(value, list):
                            if key == 'x' or key == 'x_new':
                                text_area.insert(tk.END, f"{key}: [")
                                for j, component in enumerate(value):
                                    text_area.insert(tk.END, f"x{j+1}={component:.8f}")
                                    if j < len(value) - 1:
                                        text_area.insert(tk.END, ", ")
                                text_area.insert(tk.END, "]\n")
                            elif key == 'F(x)':
                                text_area.insert(tk.END, f"{key}: [")
                                for j, component in enumerate(value):
                                    text_area.insert(tk.END, f"F{j+1}={component:.8f}")
                                    if j < len(value) - 1:
                                        text_area.insert(tk.END, ", ")
                                text_area.insert(tk.END, "]\n")
                            elif key == 'J(x)':
                                text_area.insert(tk.END, f"{key}: Jacobian Matrix\n")
                                for row in value:
                                    text_area.insert(tk.END, "  [")
                                    for j, component in enumerate(row):
                                        text_area.insert(tk.END, f"{component:.6f}")
                                        if j < len(row) - 1:
                                            text_area.insert(tk.END, ", ")
                                    text_area.insert(tk.END, "]\n")
                            elif key == 'delta':
                                text_area.insert(tk.END, f"{key}: [")
                                for j, component in enumerate(value):
                                    text_area.insert(tk.END, f"Δx{j+1}={component:.8f}")
                                    if j < len(value) - 1:
                                        text_area.insert(tk.END, ", ")
                                text_area.insert(tk.END, "]\n")
                            else:
                                text_area.insert(tk.END, f"{key}: {value}\n")
                        elif key == 'error':
                            text_area.insert(tk.END, f"{key}: {value:.10e}\n")
                        elif key != 'formula':  # Skip formula as it's redundant for each iteration
                            text_area.insert(tk.END, f"{key}: {value}\n")
                else:
                    # For other methods
                    for key, value in data.items():
                        if isinstance(value, (int, float)):
                            text_area.insert(tk.END, f"{key}: {value:.10f}\n")
                        else:
                            text_area.insert(tk.END, f"{key}: {value}\n")
            else:
                text_area.insert(tk.END, f"Data: {data}\n")

            text_area.insert(tk.END, "\n")

        text_area.configure(state='disabled')  # Make read-only

        # Close button - styled like the welcome page buttons
        close_button = tk.Button(
            all_iter_window,
            text="Close",
            command=all_iter_window.destroy,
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
        close_button.place(relx=0.5, rely=0.9, anchor=tk.CENTER, width=150, height=40)

    def back_to_welcome(self):
        """Return to the welcome window."""
        self.root.destroy()
        from gui.welcome_window import WelcomeWindow
        WelcomeWindow().run()

