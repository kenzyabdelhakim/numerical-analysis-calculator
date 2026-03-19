import tkinter as tk
from tkinter import ttk
import subprocess
import os
import sys

# Add the current directory to the path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

class NewtonLauncherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Newton-Raphson System Solver")
        self.root.geometry("600x400")
        self.root.minsize(500, 350)
        
        # Configure main frame
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title frame
        title_frame = ttk.Frame(self.main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = ttk.Label(
            title_frame, 
            text="Newton-Raphson System Solver", 
            font=("Arial", 16, "bold")
        )
        title_label.pack(side=tk.LEFT, pady=(0, 20))
        
        # Examples frame
        examples_frame = ttk.LabelFrame(self.main_frame, text="Available Examples")
        examples_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Example 1 - 2D system (x^2 + y^2 = 4, x^2 - y^2 = 1)
        example1_frame = ttk.Frame(examples_frame, padding=10)
        example1_frame.pack(fill=tk.X)
        
        example1_label = ttk.Label(
            example1_frame,
            text="Two Variable System: x^2 + y^2 = 4, x^2 - y^2 = 1",
            font=("Arial", 10)
        )
        example1_label.pack(side=tk.LEFT, padx=(0, 10))
        
        example1_button = ttk.Button(
            example1_frame,
            text="Run",
            command=self.run_example1
        )
        example1_button.pack(side=tk.RIGHT)
        
        # Example 2 - 3D system (from handwritten notes)
        example2_frame = ttk.Frame(examples_frame, padding=10)
        example2_frame.pack(fill=tk.X)
        
        example2_label = ttk.Label(
            example2_frame,
            text="Three Variable System: From handwritten notes",
            font=("Arial", 10)
        )
        example2_label.pack(side=tk.LEFT, padx=(0, 10))
        
        example2_button = ttk.Button(
            example2_frame,
            text="Run",
            command=self.run_example2
        )
        example2_button.pack(side=tk.RIGHT)
        
        # Add a separator
        ttk.Separator(self.main_frame, orient='horizontal').pack(fill=tk.X, pady=15)
        
        # Footer with exit button
        footer_frame = ttk.Frame(self.main_frame)
        footer_frame.pack(fill=tk.X)
        
        # Add README button
        readme_button = ttk.Button(
            footer_frame,
            text="View Documentation",
            command=self.open_readme
        )
        readme_button.pack(side=tk.LEFT)
        
        exit_button = ttk.Button(
            footer_frame,
            text="Exit",
            command=self.root.destroy
        )
        exit_button.pack(side=tk.RIGHT)
    
    def run_example1(self):
        """Run the 2D system example"""
        print("Running 2D system example...")
        
        try:
            # Get the script's directory
            script_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Run the example
            example_path = os.path.join(script_dir, "example_newton_system.py")
            
            # Use sys.executable to get the current Python interpreter
            subprocess.Popen([sys.executable, example_path])
            
        except Exception as e:
            print(f"Error running example: {e}")
    
    def run_example2(self):
        """Run the 3D system example from handwritten notes"""
        print("Running 3D system example...")
        
        try:
            # Get the script's directory
            script_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Run the example
            example_path = os.path.join(script_dir, "example_nonlinear_system.py")
            
            # Use sys.executable to get the current Python interpreter
            subprocess.Popen([sys.executable, example_path])
            
        except Exception as e:
            print(f"Error running example: {e}")
    
    def open_readme(self):
        """Open the README file for the Newton-Raphson GUI"""
        try:
            # Get the script's directory
            script_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Path to the README file
            readme_path = os.path.join(script_dir, "README_NEWTON_GUI.md")
            
            # Check if the README file exists
            if os.path.exists(readme_path):
                # Open the README file with the default application
                if sys.platform == 'win32':
                    os.startfile(readme_path)
                elif sys.platform == 'darwin':  # macOS
                    subprocess.Popen(['open', readme_path])
                else:  # Linux
                    subprocess.Popen(['xdg-open', readme_path])
            else:
                print(f"README file not found at {readme_path}")
                
        except Exception as e:
            print(f"Error opening README: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = NewtonLauncherApp(root)
    root.mainloop() 