import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import numpy as np
import sys
import os

# Add the current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

class NewtonRaphsonResultsWindow:
    def __init__(self, root, solution, iterations, all_x, all_fx, all_jx=None, all_deltas=None):
        self.root = root
        self.solution = solution
        self.iterations = iterations
        self.all_x = all_x
        self.all_fx = all_fx
        self.all_jx = all_jx
        self.all_deltas = all_deltas
        
        # Configure the root window
        self.root.title("Newton-Raphson Results")
        self.root.geometry("800x600")
        self.root.configure(bg="black")
        
        # Create notebook with tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create frames for each tab
        self.summary_frame = tk.Frame(self.notebook, bg="black")
        self.iterations_frame = tk.Frame(self.notebook, bg="black")
        
        self.notebook.add(self.summary_frame, text="Solution Summary")
        self.notebook.add(self.iterations_frame, text="All Iterations")
        
        # Create content for summary tab
        self.create_summary_tab()
        
        # Create content for iterations tab
        self.create_iterations_tab()
    
    def create_summary_tab(self):
        # Create frame with a black background
        frame = tk.Frame(self.summary_frame, bg="black")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Header frame with red background
        header_frame = tk.Frame(frame, bg="red")
        header_frame.pack(fill=tk.X, pady=(10, 20))
        
        # Add header content
        header_label = tk.Label(
            header_frame, 
            text="NEWTON-RAPHSON SYSTEM SOLUTION", 
            font=("Arial", 16, "bold"),
            fg="white",
            bg="red"
        )
        header_label.pack(side=tk.LEFT, pady=10, padx=20)
        
        # Method formula
        formula_label = tk.Label(
            frame,
            text="Newton-Raphson Method: xₖ₊₁ = xₖ - [F(xₖ)(DF(xₖ))⁻¹]",
            font=("Arial", 12),
            fg="#00FFFF",  # Cyan
            bg="black"
        )
        formula_label.pack(pady=10)
        
        # Solution Vector label
        solution_vector_label = tk.Label(
            frame,
            text="Solution Vector:",
            font=("Arial", 12, "bold"),
            fg="red",
            bg="black"
        )
        solution_vector_label.pack(pady=(10, 0))
        
        # Format the solution
        solution_text = "x = ["
        for i, val in enumerate(self.solution):
            solution_text += f"x{i+1} = {val:.6f}"
            if i < len(self.solution) - 1:
                solution_text += ", "
        solution_text += "]"
        
        solution_label = tk.Label(
            frame,
            text=solution_text,
            font=("Courier New", 12),
            fg="white",
            bg="black"
        )
        solution_label.pack(pady=5)
        
        # Create convergence information with black background and white text
        error = np.linalg.norm(self.all_fx[-1])
        convergence_frame = tk.Frame(frame, bg="black")
        convergence_frame.pack(pady=10)
        
        convergence_label = tk.Label(
            convergence_frame,
            text=f"Converged in {self.iterations} iterations with error {error:.6e}",
            font=("Arial", 12),
            fg="white",
            bg="black",
            bd=1,
            relief=tk.SOLID
        )
        convergence_label.pack(padx=10, pady=10)
    
    def create_iterations_tab(self):
        # Create frame with a black background
        frame = tk.Frame(self.iterations_frame, bg="black")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Header frame with red background
        header_frame = tk.Frame(frame, bg="red")
        header_frame.pack(fill=tk.X, pady=(5, 10))
        
        # Add header content
        header_label = tk.Label(
            header_frame, 
            text="ALL ITERATIONS", 
            font=("Arial", 16, "bold"),
            fg="white",
            bg="red"
        )
        header_label.pack(side=tk.LEFT, pady=5, padx=20)
        
        # Summary information
        info_frame = tk.Frame(frame, bg="black")
        info_frame.pack(fill=tk.X)
        
        info_text = tk.Text(info_frame, height=4, bg="black", fg="white", font=("Consolas", 10))
        info_text.pack(fill=tk.X, padx=5)
        info_text.insert(tk.END, f"Method: Newton-Raphson Method\n")
        info_text.insert(tk.END, f"Total Iterations: {self.iterations}\n")
        
        solution_text = "Final Solution: ["
        for i, val in enumerate(self.solution):
            solution_text += f"x{i+1} = {val:.6f}"
            if i < len(self.solution) - 1:
                solution_text += ", "
        solution_text += "]\n"
        info_text.insert(tk.END, solution_text)
        
        error = np.linalg.norm(self.all_fx[-1])
        info_text.insert(tk.END, f"Final Error: {error:.15e}")
        info_text.config(state=tk.DISABLED)
        
        # Create a horizontal line
        separator = tk.Frame(frame, height=2, bd=1, relief=tk.SUNKEN, bg="white")
        separator.pack(fill=tk.X, padx=5, pady=5)
        
        # Create a scrolled text widget for iterations
        iterations_text = scrolledtext.ScrolledText(
            frame, 
            bg="black", 
            fg="white", 
            font=("Consolas", 10),
            height=20
        )
        iterations_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Populate with iteration data
        for i in range(len(self.all_x)):
            x = self.all_x[i]
            fx = self.all_fx[i]
            
            iterations_text.insert(tk.END, f"ITERATION {i}:\n")
            iterations_text.insert(tk.END, "-" * 70 + "\n")
            iterations_text.insert(tk.END, f"iteration: {i}\n")
            
            # Format x vector
            x_str = "x: ["
            for j, val in enumerate(x):
                x_str += f"x{j+1}={val:.8f}"
                if j < len(x) - 1:
                    x_str += ", "
            x_str += "]\n"
            iterations_text.insert(tk.END, x_str)
            
            # Format F(x) vector
            fx_str = "F(x): ["
            for j, val in enumerate(fx):
                fx_str += f"F{j+1}={val:.8f}"
                if j < len(fx) - 1:
                    fx_str += ", "
            fx_str += "]\n"
            iterations_text.insert(tk.END, fx_str)
            
            # Display Jacobian if available
            if self.all_jx is not None and i > 0:
                jx = self.all_jx[i-1]
                iterations_text.insert(tk.END, "J(x): Jacobian Matrix\n")
                for row in jx:
                    row_str = "  ["
                    for j, val in enumerate(row):
                        row_str += f"{val:.6f}"
                        if j < len(row) - 1:
                            row_str += ", "
                    row_str += "]\n"
                    iterations_text.insert(tk.END, row_str)
            
            # Display delta if available
            if self.all_deltas is not None and i > 0:
                delta = self.all_deltas[i-1]
                delta_str = "delta: ["
                for j, val in enumerate(delta):
                    delta_str += f"Δx{j+1}={val:.8f}"
                    if j < len(delta) - 1:
                        delta_str += ", "
                delta_str += "]\n"
                iterations_text.insert(tk.END, delta_str)
            
            # Show x_new (which is the same as x in this case)
            iterations_text.insert(tk.END, f"x_new: {x_str}")
            
            # Calculate error
            if i > 0:
                error = np.linalg.norm(x - self.all_x[i-1])
                iterations_text.insert(tk.END, f"error: {error:.10e}\n")
            else:
                iterations_text.insert(tk.END, "error: inf\n")
            
            iterations_text.insert(tk.END, "\n")
        
        # Make text widget read-only
        iterations_text.config(state=tk.DISABLED)
        
        # Add a close button
        button_frame = tk.Frame(frame, bg="black")
        button_frame.pack(pady=10)
        
        close_button = tk.Button(
            button_frame,
            text="Close",
            font=("Arial", 10, "bold"),
            bg="red",
            fg="white",
            command=self.root.destroy
        )
        close_button.pack(side=tk.RIGHT, padx=10)

def display_gui_results(solution, iterations, all_x, all_fx, all_jx=None, all_deltas=None):
    """
    Display Newton-Raphson results in a GUI window.
    
    Parameters:
        solution (numpy.ndarray): Final solution vector
        iterations (int): Number of iterations taken
        all_x (list): List of all intermediate x values
        all_fx (list): List of all intermediate function values
        all_jx (list, optional): List of all Jacobian matrices
        all_deltas (list, optional): List of all step vectors
    """
    root = tk.Tk()
    app = NewtonRaphsonResultsWindow(root, solution, iterations, all_x, all_fx, all_jx, all_deltas)
    root.mainloop()

if __name__ == "__main__":
    # Example usage with dummy data
    solution = np.array([0.5, 0.003, -1.57])
    iterations = 5
    all_x = [np.zeros(3), np.array([0.1, 0.1, 0.1]), np.array([0.3, 0.002, -1.0]), 
             np.array([0.45, 0.0025, -1.4]), np.array([0.49, 0.003, -1.56]), solution]
    all_fx = [np.ones(3), np.array([0.5, 0.5, 0.5]), np.array([0.2, 0.1, 0.1]), 
              np.array([0.05, 0.01, 0.01]), np.array([0.01, 0.001, 0.001]), np.zeros(3)]
    
    # Create dummy Jacobian matrices (3x3)
    all_jx = [np.eye(3) * i for i in range(1, len(all_x))]
    
    # Create dummy deltas
    all_deltas = [all_x[i] - all_x[i-1] for i in range(1, len(all_x))]
    
    display_gui_results(solution, iterations, all_x, all_fx, all_jx, all_deltas) 