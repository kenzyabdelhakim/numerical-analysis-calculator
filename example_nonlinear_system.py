import numpy as np
from methods.newton_raphson_system import newton_raphson_system
from results_display import display_gui_results

def main():
    """
    Example of using Newton-Raphson method for the system:
    f1(x) = 3x₁ - cos(x₂x₃) - 0.5 = 0
    f2(x) = 4x₁² - 625x₂² + 2x₃ - 1 = 0 
    f3(x) = e^(-x₁x₂) + 20x₃ + (10π-3)/3 = 0
    """
    # Define the system of equations
    def F(x):
        return np.array([
            3*x[0] - np.cos(x[1]*x[2]) - 0.5,
            4*x[0]**2 - 625*x[1]**2 + 2*x[2] - 1,
            np.exp(-x[0]*x[1]) + 20*x[2] + (10*np.pi-3)/3
        ])
    
    # Define the Jacobian matrix
    def J(x):
        return np.array([
            [3, x[2]*np.sin(x[1]*x[2]), x[1]*np.sin(x[1]*x[2])],
            [8*x[0], -1250*x[1], 2],
            [-x[1]*np.exp(-x[0]*x[1]), -x[0]*np.exp(-x[0]*x[1]), 20]
        ])
    
    # Initial guess based on the handwritten notes
    x0 = np.array([0.0, 0.0, 0.0])  # Starting with zeros
    
    print("Solving nonlinear system using Newton-Raphson method...")
    print("Initial guess:", x0)
    
    # Solve using Newton-Raphson method
    solution, iterations, all_x, all_fx, all_jx, all_deltas = newton_raphson_system(
        F, J, x0, tol=1e-8, max_iter=20, verbose=True
    )
    
    print("\nCalculation complete!")
    print(f"Solution found in {iterations} iterations.")
    
    # Show results in GUI
    display_gui_results(solution, iterations, all_x, all_fx, all_jx, all_deltas)

if __name__ == "__main__":
    main() 