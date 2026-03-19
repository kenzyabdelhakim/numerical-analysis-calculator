import os
import sys

# Add the current directory to the Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from gui.welcome_window import WelcomeWindow

def main():
    """Entry point for the Numerical Methods Solver application."""
    app = WelcomeWindow()
    app.run()

if __name__ == "__main__":
    main()