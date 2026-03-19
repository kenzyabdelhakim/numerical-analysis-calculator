import numpy as np
from methods.newton_raphson_system import newton_raphson_system
from results_display import display_gui_results

def main():
    """
    Example of using Newton-Raphson method to solve a system of nonlinear equations.
    System:
        f1(x,y) = x^2 + y^2 - 4 = 0
        f2(x,y) = x^2 - y^2 - 1 = 0
    """
    # Define the system of equations
    def F(x):
        return np.array([
            x[0]**2 + x[1]**2 - 4,  # f1(x,y) = x^2 + y^2 - 4 = 0
            x[0]**2 - x[1]**2 - 1   # f2(x,y) = x^2 - y^2 - 1 = 0
        ])
    
    # Define the Jacobian matrix
    def J(x):
        return np.array([
            [2*x[0], 2*x[1]],
            [2*x[0], -2*x[1]]
        ])
    
    # Initial guess
    x0 = np.array([1.0, 1.0])
    
    print("Solving 2D nonlinear system using Newton-Raphson method...")
    print("Initial guess:", x0)
    print("Equations: x^2 + y^2 = 4, x^2 - y^2 = 1")
    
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