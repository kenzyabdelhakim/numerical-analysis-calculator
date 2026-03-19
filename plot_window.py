import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
import matplotlib as mpl

class PlotWindow:
    def __init__(self, result_data):
        self.root = tk.Tk()
        self.root.title("Convergence Plot")
        self.root.geometry("800x600")

        # Configure matplotlib for better visibility on background
        plt.rcParams.update({
            'font.size': 12,
            'font.weight': 'bold',
            'lines.linewidth': 2.5,
            'axes.labelweight': 'bold',
            'axes.titleweight': 'bold',
            'axes.titlesize': 14,
            'axes.labelsize': 12,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'legend.fontsize': 10,
            'figure.titlesize': 16
        })

        # Load the background image for the plot window
        try:
            # Try to load with PIL (supports more formats)
            image_path = r"C:/Users/Data/Downloads/back.png"
            # Convert backslashes to forward slashes for better compatibility
            image_path = image_path.replace("\\", "/")
            pil_image = Image.open(image_path)

            # Resize the image to fit the window
            window_width, window_height = 800, 600
            pil_image = pil_image.resize((window_width, window_height), Image.LANCZOS)

            # Convert PIL image to Tkinter PhotoImage
            self.bg_image = ImageTk.PhotoImage(pil_image)

            # Create a label to display the image as background
            self.bg_label = tk.Label(self.root, image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

            print(f"Successfully loaded background image for plot window")
        except Exception as e:
            print(f"Error loading background image for plot window: {e}")
            # If image loading fails, use a black background
            self.root.configure(bg="black")

        # Create figure with transparent background
        self.fig, self.ax = plt.subplots(figsize=(8, 6), dpi=100)
        self.fig.patch.set_alpha(0.7)  # Semi-transparent figure background

        # Set the axes background to be semi-transparent
        self.ax.patch.set_alpha(0.7)

        # Plot the data
        self.plot_convergence(result_data)

        # Customize the plot appearance to be more visible on the background
        self.ax.grid(True, alpha=0.7)
        self.ax.tick_params(colors='black', labelsize=10)
        for spine in self.ax.spines.values():
            spine.set_color('black')
            spine.set_linewidth(1.5)

        # Embed plot directly on the background
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.draw()
        canvas_widget = self.canvas.get_tk_widget()
        canvas_widget.place(relx=0.5, rely=0.45, anchor=tk.CENTER, width=700, height=450)

        # Close button directly on the background
        close_button = tk.Button(
            self.root,
            text="Close",
            command=self.root.destroy,
            font=('Arial', 12),
            bg='#cc0000',  # Red background to match welcome page buttons
            fg='white',
            activebackground='#990000',
            activeforeground='white',
            padx=20,
            pady=5
        )
        close_button.place(relx=0.5, rely=0.85, anchor=tk.CENTER)

        self.root.mainloop()

    def plot_convergence(self, result):
        """Plot the convergence of the method."""
        iterations = result['iterations_data']

        if 'c' in iterations[0]:
            # For bisection and false position methods
            roots = [step['c'] for step in iterations]
            errors = [step['error'] for step in iterations]

            self.ax.plot(range(1, len(roots)+1), roots, 'bo-', label='Root Estimate')
            self.ax.set_xlabel('Iteration')
            self.ax.set_ylabel('Root Estimate')
            self.ax.set_title('Convergence of Root Estimate')

            # Add error plot on secondary axis
            ax2 = self.ax.twinx()
            ax2.plot(range(1, len(errors)+1), errors, 'r--', label='Error')
            ax2.set_ylabel('Error', color='r')
            ax2.tick_params(axis='y', labelcolor='r')

            self.ax.legend(loc='upper left')
            ax2.legend(loc='upper right')

        elif 'x_next' in iterations[0]:
            # For fixed point method
            x_vals = [step['x_prev'] for step in iterations]
            errors = [step['error'] for step in iterations]

            self.ax.plot(range(1, len(x_vals)+1), x_vals, 'bo-', label='x values')
            self.ax.set_xlabel('Iteration')
            self.ax.set_ylabel('x values')
            self.ax.set_title('Fixed Point Method Convergence')

            # Add error plot
            ax2 = self.ax.twinx()
            ax2.plot(range(1, len(errors)+1), errors, 'r--', label='Error')
            ax2.set_ylabel('Error', color='r')
            ax2.tick_params(axis='y', labelcolor='r')

            self.ax.legend(loc='upper left')
            ax2.legend(loc='upper right')

        elif 'x_new' in iterations[0] and 'x' in iterations[0]:
            # For Newton-Raphson method
            x_vals = [step['x'] for step in iterations]
            errors = [step['error'] for step in iterations]

            self.ax.plot(range(1, len(x_vals)+1), x_vals, 'bo-', label='x values')
            self.ax.set_xlabel('Iteration')
            self.ax.set_ylabel('x values')
            self.ax.set_title('Newton-Raphson Method Convergence')

            # Add error plot
            ax2 = self.ax.twinx()
            ax2.plot(range(1, len(errors)+1), errors, 'r--', label='Error')
            ax2.set_ylabel('Error', color='r')
            ax2.tick_params(axis='y', labelcolor='r')

            self.ax.legend(loc='upper left')
            ax2.legend(loc='upper right')

        else:
            # For secant method
            x_vals = [step['x_new'] for step in iterations]
            errors = [step['error'] for step in iterations]

            self.ax.plot(range(1, len(x_vals)+1), x_vals, 'bo-', label='x values')
            self.ax.set_xlabel('Iteration')
            self.ax.set_ylabel('x values')
            self.ax.set_title('Secant Method Convergence')

            # Add error plot
            ax2 = self.ax.twinx()
            ax2.plot(range(1, len(errors)+1), errors, 'r--', label='Error')
            ax2.set_ylabel('Error', color='r')
            ax2.tick_params(axis='y', labelcolor='r')

            self.ax.legend(loc='upper left')
            ax2.legend(loc='upper right')