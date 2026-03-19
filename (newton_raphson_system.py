import numpy as np

def newton_raphson_system(F, J, x0, tol=1e-6, max_iter=100, verbose=False):
    """
    Newton-Raphson method for solving systems of nonlinear equations F(x) = 0.
    
    Parameters:
        F (function): Function that returns the system output (n x 1 vector).
        J (function): Function that returns the Jacobian matrix (n x n).
        x0 (numpy.ndarray): Initial guess (n x 1).
        tol (float): Tolerance for convergence.
        max_iter (int): Maximum number of iterations.
        verbose (bool): Whether to print iteration information during execution.
        
    Returns:
        tuple: (x, iterations, all_x, all_fx) where:
               - x is the solution vector
               - iterations is the number of iterations taken
               - all_x is a list of all intermediate x values
               - all_fx is a list of all intermediate function values
    """
    x = x0.copy()
    
    # Store all iterations
    all_x = [x.copy()]
    all_fx = [F(x)]
    
    for iterations in range(max_iter):
        Fx = F(x)
        Jx = J(x)
        
        try:
            delta = np.linalg.solve(Jx, -Fx)
        except np.linalg.LinAlgError:
            if verbose:
                print("Singular Jacobian encountered. Stopping iterations.")
            break
            
        x_new = x + delta
        
        # Store iteration results
        all_x.append(x_new.copy())
        all_fx.append(F(x_new))
        
        if verbose:
            print(f"Iteration {iterations+1}: x = {x_new}, |Δx| = {np.linalg.norm(delta)}")
        
        if np.linalg.norm(delta) < tol:
            return x_new, iterations + 1, all_x, all_fx
        
        x = x_new
    
    if verbose and iterations == max_iter - 1:
        print(f"Maximum iterations reached without convergence.")
        
    return x, iterations + 1, all_x, all_fx

def display_results(all_x, all_fx, precision=4):
    """
    Display all iterations of the Newton-Raphson method in an organized format.
    
    Parameters:
        all_x (list): List of all x values from iterations.
        all_fx (list): List of all function values from iterations.
        precision (int): Number of decimal places to display.
    """
    print("\nNewton-Raphson Method - All Iterations")
    print("-" * 50)
    
    for i, (x, fx) in enumerate(zip(all_x, all_fx)):
        x_str = np.array2string(x, precision=precision)
        fx_str = np.array2string(fx, precision=precision)
        
        print(f"Iteration {i}:")
        print(f"  x = {x_str}")
        print(f"  F(x) = {fx_str}")
        
        if i > 0:
            error = np.linalg.norm(x - all_x[i-1])
            print(f"  |Δx| = {error:.{precision}e}")
            
        print("-" * 30)