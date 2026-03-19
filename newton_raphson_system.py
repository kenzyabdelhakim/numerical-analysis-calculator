import numpy as np
from utils.parser import parse_function
from sympy import symbols, diff, lambdify
import sympy as sp
import traceback
import re

def newton_raphson_simple(f_str, x0, max_iter=100, tol=1e-6):
    """
    Simple Newton-Raphson method for solving nonlinear equations f(x) = 0.
    
    Parameters:
        f_str (str): String representation of the function.
        x0 (float): Initial guess.
        max_iter (int): Maximum number of iterations.
        tol (float): Tolerance for convergence.
        
    Returns:
        dict: Dictionary containing the solution, iterations, error, and other information
    """
    try:
        # Parse the function
        f = parse_function(f_str, 'x')
        
        # Create derivative function using sympy
        x_sym = sp.symbols('x')
        f_sym = sp.sympify(f_str.replace('^', '**'))
        fprime_sym = sp.diff(f_sym, x_sym)
        fprime = sp.lambdify(x_sym, fprime_sym, "numpy")
        
        x = float(x0)
        iterations_data = []
        
        # Store initial point
        iterations_data.append({
            'x': x,
            'f(x)': f(x),
            'f\'(x)': fprime(x),
            'next_x': x
        })
        
        for iteration in range(max_iter):
            # Calculate function value and derivative
            fx = f(x)
            fpx = fprime(x)
            
            # Check if derivative is close to zero
            if abs(fpx) < 1e-10:
                return {
                    'root': x,
                    'iterations': iteration,
                    'error': float('inf'),
                    'success': False,
                    'message': "Derivative close to zero. Method failed.",
                    'iterations_data': iterations_data
                }
            
            # Newton-Raphson formula: x_{n+1} = x_n - f(x_n)/f'(x_n)
            x_new = x - fx / fpx
            error = abs(x_new - x)
            
            # Store iteration data
            iterations_data.append({
                'x': x,
                'f(x)': fx,
                'f\'(x)': fpx,
                'next_x': x_new,
                'error': error
            })
            
            # Check for convergence
            if error < tol:
                return {
                    'root': x_new,
                    'iterations': iteration + 1,
                    'error': error,
                    'success': True,
                    'message': f"Converged after {iteration + 1} iterations.",
                    'iterations_data': iterations_data
                }
            
            x = x_new
        
        # If max iterations reached
        return {
            'root': x,
            'iterations': max_iter,
            'error': error,
            'success': False,
            'message': f"Maximum iterations ({max_iter}) reached.",
            'iterations_data': iterations_data
        }
        
    except Exception as e:
        return {
            'root': None,
            'iterations': 0,
            'error': None,
            'success': False,
            'message': f"Method failed: {str(e)}",
            'iterations_data': []
        }

def auto_newton_raphson_system(F_strs, x0, tol=1e-6, max_iter=100):
    """
    Newton-Raphson method for solving systems of nonlinear equations F(x) = 0.
    Automatically computes the Jacobian matrix.
    
    Parameters:
        F_strs (list): List of string representations of the system equations.
        x0 (list): Initial guess vector.
        tol (float): Tolerance for convergence.
        max_iter (int): Maximum number of iterations.
        
    Returns:
        dict: Dictionary containing the solution vector, iterations, error, and other information
    """
    try:
        # Always print debug information
        verbose = True
        
        # Convert x0 to numpy array
        x0 = np.array(x0, dtype=float)
        n = len(x0)  # Number of variables
        
        # Number of equations in the system
        m = len(F_strs)
        
        print(f"Processing system with {m} equations and {n} variables")
        print(f"Initial guess: {x0}")
        print(f"Equations: {F_strs}")
        
        # Create symbolic variables for automatic Jacobian calculation
        x_vars = [sp.Symbol(f'x{i+1}') for i in range(n)]
        
        # Parse the system of equations
        F_sym = []
        preprocessed_F_strs = []
        
        for eq_str in F_strs:
            # Clean up equation string - remove '=0' if present
            if '=' in eq_str:
                eq_str = eq_str.split('=')[0].strip()
            
            print(f"Original equation: {eq_str}")
            
            # Prepare equation for sympy (replace ^ with **)
            eq_str = eq_str.replace('^', '**')
            
            # Handle parentheses with exponents like (x1)^2 -> (x1)**2
            eq_str = re.sub(r'\(([^\)]+)\)\^(\d+)', r'(\1)**\2', eq_str)
            
            # Add explicit multiplication for constants next to variables: 2x -> 2*x
            for i in range(n):
                var = f'x{i+1}'
                # Match digit followed by variable, add * between
                eq_str = re.sub(r'(\d)(' + re.escape(var) + r')', r'\1*\2', eq_str)
                
                # Handle constants in brackets followed by variables: (3.14)x1 -> (3.14)*x1
                eq_str = re.sub(r'(\([0-9.]+\))(' + re.escape(var) + r')', r'\1*\2', eq_str)
            
            # Handle adjacent variables like x1x2 -> x1*x2
            for i in range(n):
                for j in range(n):
                    eq_str = eq_str.replace(f'x{i+1}x{j+1}', f'x{i+1}*x{j+1}')
            
            # Handle trig functions with proper parentheses and implicit multiplication
            trig_funcs = ['sin', 'cos', 'tan', 'exp', 'log', 'ln']
            for func in trig_funcs:
                # Process functions with variables inside
                for i in range(n):
                    # Handle cases like: cos(x1) -> correct already
                    # Handle cases like: cos(x1x2) -> cos(x1*x2)
                    pattern = f"{func}\\(([^\\)]*)\\)"
                    matches = re.findall(pattern, eq_str)
                    for match in matches:
                        content = match
                        # Process the content inside parentheses for variable products
                        for j in range(n):
                            for k in range(n):
                                content = content.replace(f'x{j+1}x{k+1}', f'x{j+1}*x{k+1}')
                        
                        # Replace in the original string
                        eq_str = eq_str.replace(f"{func}({match})", f"{func}({content})")
                
                # Handle cases like cosx1 -> cos(x1) without existing parentheses
                for i in range(n):
                    var = f'x{i+1}'
                    eq_str = eq_str.replace(f"{func}{var}", f"{func}({var})")
                    
                    # Pattern for function followed by expression without parentheses
                    eq_str = re.sub(f"{func}([^(]{{1,3}})", f"{func}(\\1)", eq_str)
            
            # Handle special numbers like pi
            eq_str = eq_str.replace("3.14159265359", "pi")
            
            # Handle operations on constants: 10(3.14) -> 10*(3.14)
            eq_str = re.sub(r'(\d+)\s*\(([^)]+)\)', r'\1*(\2)', eq_str)
            
            # Handle division without spaces: 3/3 -> 3/3 (already correct)
            # but ensure there are no misinterpretations
            
            print(f"Preprocessed equation: {eq_str}")
            
            # Save preprocessed string
            preprocessed_F_strs.append(eq_str)
            
            try:
                # Parse with sympy
                F_sym.append(sp.sympify(eq_str))
                print(f"Successfully parsed equation: {eq_str}")
            except Exception as e:
                print(f"Error parsing equation '{eq_str}': {str(e)}")
                traceback.print_exc()
                raise ValueError(f"Error parsing equation '{eq_str}': {str(e)}")
        
        # Calculate Jacobian matrix symbolically
        J_sym = []
        for i in range(m):
            row = []
            for j in range(n):
                try:
                    derivative = sp.diff(F_sym[i], x_vars[j])
                    row.append(derivative)
                except Exception as e:
                    print(f"Error calculating derivative of {F_sym[i]} with respect to {x_vars[j]}: {str(e)}")
                    # Use a default derivative of 1 to avoid complete failure
                    row.append(1)
            J_sym.append(row)
        
        # Convert to string representations
        J_strs = []
        for row in J_sym:
            for elem in row:
                J_strs.append(str(elem))
        
        print(f"Automatically calculated Jacobian: {J_strs}")
        
        # Create the system function F(x)
        def F(x):
            result = np.zeros(m)
            all_zero = True
            success = True
            
            # Print debug information
            print(f"\nEvaluating system at x = {x}")
            print(f"Equations to evaluate: {preprocessed_F_strs}")
            
            for i in range(m):
                try:
                    f_i = parse_function(preprocessed_F_strs[i], ['x' + str(j+1) for j in range(n)])
                    # Call with dictionary of variables
                    var_dict = {f'x{j+1}': x[j] for j in range(n)}
                    result[i] = f_i(**var_dict)
                    print(f"Equation {i+1}: {preprocessed_F_strs[i]} = {result[i]}")
                    
                    if abs(result[i]) > 1e-15:  # Check if the value is significantly non-zero
                        all_zero = False
                except Exception as e:
                    print(f"Error evaluating equation {i+1}: {str(e)}")
                    traceback.print_exc()
                    result[i] = 1.0  # Use a non-zero default to avoid false convergence
                    success = False
            
            # If all evaluations are zero, do a sanity check on the equations
            if all_zero:
                print("WARNING: All F(x) values are zero!")
                
                # Test with non-zero inputs to see if equations are trivial
                test_x = np.ones(n)
                has_real_equations = False
                
                for i in range(m):
                    try:
                        f_i = parse_function(preprocessed_F_strs[i], ['x' + str(j+1) for j in range(n)])
                        var_dict = {f'x{j+1}': test_x[j] for j in range(n)}
                        test_val = f_i(**var_dict)
                        print(f"Test eval of equation {i+1} at x=[1,1,...]: {test_val}")
                        
                        if abs(test_val) > 1e-10:
                            has_real_equations = True
                    except Exception as e:
                        print(f"Error in test evaluation: {str(e)}")
                
                # If we can't get non-zero values with test inputs, the system is likely trivial
                if not has_real_equations:
                    print("ERROR: System appears to have trivial equations or parsing issues.")
                    # Set a non-zero value to prevent false convergence
                    result[0] = 1.0
                    
                # If there were errors but all values are zero, the parsing is likely wrong
                if not success:
                    print("WARNING: All evaluations are zero but errors occurred - likely parsing issues")
                    result[0] = 1.0
            
            print(f"F(x) result = {result}")
            return result
        
        # Create the Jacobian function J(x)
        def J(x):
            result = np.zeros((m, n))
            for i in range(m):
                for j in range(n):
                    idx = i * n + j  # Row-major indexing
                    try:
                        if idx < len(J_strs):
                            j_expr = J_strs[idx].strip()
                            if j_expr:  # Skip empty strings
                                j_ij = parse_function(j_expr, ['x' + str(k+1) for k in range(n)])
                                # Call with dictionary of variables
                                var_dict = {f'x{k+1}': x[k] for k in range(n)}
                                result[i, j] = j_ij(**var_dict)
                    except Exception as e:
                        print(f"Error evaluating Jacobian element ({i},{j}): {str(e)}")
                        result[i, j] = 1  # Use a default derivative of 1
            return result
        
        x = x0.copy()
        iterations_data = []
        
        # Format to match handwritten notes
        formula_explanation = "Newton-Raphson Method: xₖ₊₁ = xₖ - [F(xₖ)(DF(xₖ))⁻¹]"
        
        # Evaluate initial F(x)
        Fx_initial = F(x)
        print(f"Initial F(x): {Fx_initial}")
        
        iterations_data.append({
            'iteration': 0,
            'x': x.tolist(),
            'F(x)': Fx_initial.tolist(),
            'formula': formula_explanation,
            'x_new': x.tolist(),
            'error': float('inf')
        })
        
        # Check if initial F(x) is already close to zero
        initial_error = np.linalg.norm(Fx_initial)
        if initial_error < tol:
            print(f"Initial guess is already a solution with error {initial_error}")
            
            # Special case: If system is all zeros at the start, this is suspicious
            # Let the user know this might not be a real solution
            if np.all(np.abs(Fx_initial) < 1e-10):
                print("WARNING: All function values are zero at the initial point. This may indicate:")
                print("1. Your system is trivial (all equations = 0 regardless of input)")
                print("2. There's an issue with equation parsing")
                print("3. The initial guess happens to be an exact solution")
                print("Continuing with calculation but results may be meaningless.")
                
                return {
                    'solution': x.tolist(),
                    'iterations': 1,
                    'error': initial_error,
                    'converged': False,
                    'message': f"Initial F(x) is all zeros. This may indicate parsing issues or trivial equations.",
                    'iterations_data': iterations_data,
                    'formula': formula_explanation
                }
            
            return {
                'solution': x.tolist(),
                'iterations': 1,
                'error': initial_error,
                'converged': True,
                'message': f"Initial guess is already a solution.",
                'iterations_data': iterations_data,
                'formula': formula_explanation
            }
            
        for iterations in range(max_iter):
            Fx = F(x)
            Jx = J(x)
            
            print(f"Iteration {iterations+1}:")
            print(f"x = {x}")
            print(f"F(x) = {Fx}")
            print(f"J(x) = {Jx}")
            
            # Check if Jacobian is singular
            try:
                # Solve J(x) * delta = -F(x)
                try:
                    delta = np.linalg.solve(Jx, -Fx)
                except np.linalg.LinAlgError:
                    if verbose:
                        print("Singular Jacobian encountered. Using regularization approach.")
                    # Try with regularization
                    n = len(x)  # Get dimension from x
                    regularization = 1e-6 * np.eye(n)
                    Jx_reg = Jx + regularization
                    try:
                        delta = np.linalg.solve(Jx_reg, -Fx)
                    except np.linalg.LinAlgError:
                        # If still singular, try with SVD-based pseudo-inverse
                        if verbose:
                            print("Using SVD-based pseudo-inverse.")
                        delta = -np.dot(np.linalg.pinv(Jx), Fx)
                
                print(f"delta = {delta}")
            except Exception as e:
                print(f"Singular Jacobian matrix. Method failed: {str(e)}")
                return {
                    'solution': None,
                    'iterations': iterations,
                    'error': None,
                    'converged': False,
                    'message': f"Error computing solution step. Please try a different initial guess.",
                    'iterations_data': iterations_data,
                    'formula': formula_explanation
                }
            
            x_new = x + delta
            error = np.linalg.norm(x_new - x)
            
            print(f"x_new = {x_new}")
            print(f"error = {error}")
            
            # Store iteration data with additional information for better visualization
            iterations_data.append({
                'iteration': iterations + 1,
                'x': x.tolist(),
                'F(x)': Fx.tolist(),
                'J(x)': Jx.tolist(),
                'delta': delta.tolist(),
                'x_new': x_new.tolist(),
                'error': error,
                'formula': formula_explanation
            })
            
            if error < tol:
                print(f"Converged after {iterations + 1} iterations with error {error}")
                
                # Double-check that the solution actually solves the system
                final_fx = F(x_new)
                residual = np.linalg.norm(final_fx)
                if residual > tol * 10:  # Allow a bit more tolerance for the residual
                    print(f"Warning: Solution has high residual {residual}")
                    return {
                        'solution': x_new.tolist(),
                        'iterations': iterations + 1,
                        'error': error,
                        'residual': residual,
                        'converged': False,
                        'message': f"Found approximate solution but residual is high ({residual:.2e}). Try a different initial guess.",
                        'iterations_data': iterations_data,
                        'formula': formula_explanation
                    }
                
                return {
                    'solution': x_new.tolist(),
                    'iterations': iterations + 1,
                    'error': error,
                    'residual': residual,
                    'converged': True,
                    'message': f"Converged after {iterations + 1} iterations.",
                    'iterations_data': iterations_data,
                    'formula': formula_explanation
                }
            
            x = x_new
        
        print(f"Maximum iterations ({max_iter}) reached with error {error}")
        return {
            'solution': x.tolist(),
            'iterations': max_iter,
            'error': error,
            'converged': False,
            'message': f"Maximum iterations ({max_iter}) reached.",
            'iterations_data': iterations_data,
            'formula': formula_explanation
        }
    
    except Exception as e:
        traceback.print_exc()
        print(f"Method failed: {str(e)}")
        return {
            'solution': None,
            'iterations': 0,
            'error': None,
            'converged': False,
            'message': f"Method failed: {str(e)}",
            'iterations_data': [],
            'formula': "Newton-Raphson Method: xₖ₊₁ = xₖ - [F(xₖ)(DF(xₖ))⁻¹]"
        }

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
        tuple: (x, iterations, all_x, all_fx, all_jx, all_deltas) where:
               - x is the solution vector
               - iterations is the number of iterations taken
               - all_x is a list of all intermediate x values
               - all_fx is a list of all intermediate function values
               - all_jx is a list of all Jacobian matrices
               - all_deltas is a list of all step vectors
    """
    try:
        x = x0.copy()
        
        # Store all iterations
        all_x = [x.copy()]
        try:
            all_fx = [F(x)]
        except Exception as e:
            if verbose:
                print(f"Error evaluating function at initial point: {str(e)}")
            return x, 0, all_x, [], [], []
            
        all_jx = []
        all_deltas = []
        
        for iterations in range(max_iter):
            try:
                Fx = F(x)
                Jx = J(x)
                
                # Store Jacobian
                all_jx.append(Jx.copy())
                
                try:
                    delta = np.linalg.solve(Jx, -Fx)
                except np.linalg.LinAlgError:
                    if verbose:
                        print("Singular Jacobian encountered. Using regularization approach.")
                    # Try with regularization
                    n = len(x)  # Get dimension from x
                    regularization = 1e-6 * np.eye(n)
                    Jx_reg = Jx + regularization
                    try:
                        delta = np.linalg.solve(Jx_reg, -Fx)
                    except np.linalg.LinAlgError:
                        # If still singular, try with SVD-based pseudo-inverse
                        if verbose:
                            print("Using SVD-based pseudo-inverse.")
                        delta = -np.dot(np.linalg.pinv(Jx), Fx)
                except Exception as e:
                    print(f"Error computing step: {str(e)}")
                    return {
                        'solution': None,
                        'iterations': iterations,
                        'error': None,
                        'converged': False,
                        'message': f"Error computing solution step. Please try a different initial guess.",
                        'iterations_data': iterations_data,
                        'formula': formula_explanation
                    }
                
                # Store delta
                all_deltas.append(delta.copy())
                
                x_new = x + delta
                
                # Store iteration results
                all_x.append(x_new.copy())
                try:
                    all_fx.append(F(x_new))
                except Exception as e:
                    if verbose:
                        print(f"Error evaluating function at new point: {str(e)}")
                    all_fx.append(np.zeros_like(Fx))
                
                if verbose:
                    print(f"Iteration {iterations+1}: x = {x_new}, |Δx| = {np.linalg.norm(delta)}")
                
                if np.linalg.norm(delta) < tol:
                    return x_new, iterations + 1, all_x, all_fx, all_jx, all_deltas
                
                x = x_new
            except Exception as e:
                if verbose:
                    print(f"Error in iteration {iterations+1}: {str(e)}")
                return x, iterations, all_x, all_fx, all_jx, all_deltas
        
        if verbose and iterations == max_iter - 1:
            print(f"Maximum iterations reached without convergence.")
            
        return x, iterations + 1, all_x, all_fx, all_jx, all_deltas
    
    except Exception as e:
        if verbose:
            print(f"Newton-Raphson method failed: {str(e)}")
        # Return what we have so far
        return x0, 0, [x0], [], [], []

def display_results(all_x, all_fx, all_jx=None, all_deltas=None, precision=4):
    """
    Display all iterations of the Newton-Raphson method in an organized box format.
    
    Parameters:
        all_x (list): List of all x values from iterations.
        all_fx (list): List of all function values from iterations.
        all_jx (list, optional): List of all Jacobian matrices.
        all_deltas (list, optional): List of all delta (step) vectors.
        precision (int): Number of decimal places to display.
    """
    n = len(all_x)  # Number of iterations + 1
    iterations = n - 1
    
    # Get terminal width (default to 80 if can't determine)
    try:
        import shutil
        terminal_width = shutil.get_terminal_size().columns
    except:
        terminal_width = 80
    
    box_width = min(terminal_width, 80)
    
    # Create box top
    print("\n" + "═" * box_width)
    
    # Create title with red background (using ANSI escape codes)
    title = "ALL ITERATIONS"
    title_padding = (box_width - len(title)) // 2
    print("\033[41m" + " " * title_padding + title + " " * (box_width - len(title) - title_padding) + "\033[0m")
    
    # Summary information
    print("║ Method: Newton-Raphson Method" + " " * (box_width - 29) + "║")
    print("║ Total Iterations: " + str(iterations) + " " * (box_width - 20 - len(str(iterations))) + "║")
    
    # Format final solution nicely
    final_x = all_x[-1]
    solution_str = "Final Solution: ["
    for i, val in enumerate(final_x):
        solution_str += f"x{i+1} = {val:.6f}"
        if i < len(final_x) - 1:
            solution_str += ", "
    solution_str += "]"
    
    # Add solution line with proper padding
    print("║ " + solution_str + " " * (box_width - 2 - len(solution_str)) + "║")
    
    # Add final error line
    error_str = f"Final Error: {np.linalg.norm(all_fx[-1]):.6e}"
    print("║ " + error_str + " " * (box_width - 2 - len(error_str)) + "║")
    
    # Separator
    print("║" + "═" * (box_width - 2) + "║")
    
    # Display iterations in compact format
    for i in range(n):
        # Current values
        x = all_x[i]
        fx = all_fx[i]
        
        # Create iteration header
        iter_header = f" ITERATION {i}:"
        print("║" + iter_header + "─" * (box_width - 2 - len(iter_header)) + "║")
        
        # Format x vector
        x_str = "x: ["
        for j, val in enumerate(x):
            x_str += f"x{j+1}={val:.6f}"
            if j < len(x) - 1:
                x_str += ", "
        x_str += "]"
        
        # Add line with proper padding
        if len(x_str) > box_width - 4:
            # Split into multiple lines if too long
            parts = []
            current = "x: ["
            for j, val in enumerate(x):
                part = f"x{j+1}={val:.6f}"
                if j < len(x) - 1:
                    part += ", "
                if len(current + part) > box_width - 4:
                    parts.append(current)
                    current = "   " + part
                else:
                    current += part
            if current.strip():
                if i == n-1:  # Last item
                    current += "]"
                parts.append(current)
            for p in parts:
                print("║ " + p + " " * (box_width - 2 - len(p)) + "║")
        else:
            print("║ " + x_str + " " * (box_width - 2 - len(x_str)) + "║")
        
        # Format F(x) vector
        fx_str = "F(x): ["
        for j, val in enumerate(fx):
            fx_str += f"F{j+1}={val:.6f}"
            if j < len(fx) - 1:
                fx_str += ", "
        fx_str += "]"
        
        # Add line with proper padding
        if len(fx_str) > box_width - 4:
            # Split into multiple lines if too long
            parts = []
            current = "F(x): ["
            for j, val in enumerate(fx):
                part = f"F{j+1}={val:.6f}"
                if j < len(fx) - 1:
                    part += ", "
                if len(current + part) > box_width - 4:
                    parts.append(current)
                    current = "      " + part
                else:
                    current += part
            if current.strip():
                if i == n-1:  # Last item
                    current += "]"
                parts.append(current)
            for p in parts:
                print("║ " + p + " " * (box_width - 2 - len(p)) + "║")
        else:
            print("║ " + fx_str + " " * (box_width - 2 - len(fx_str)) + "║")
        
        # Display Jacobian for iterations after the first
        if all_jx is not None and i > 0:
            print("║ J(x): Jacobian Matrix" + " " * (box_width - 22) + "║")
            jx = all_jx[i-1]  # Jacobian from previous step
            for row in jx:
                row_str = "  [" + ", ".join([f"{val:.4f}" for val in row]) + "]"
                print("║ " + row_str + " " * (box_width - 2 - len(row_str)) + "║")
        
        # Display delta for iterations after the first
        if all_deltas is not None and i > 0:
            delta = all_deltas[i-1]
            delta_str = "delta: ["
            for j, val in enumerate(delta):
                delta_str += f"Δx{j+1}={val:.6f}"
                if j < len(delta) - 1:
                    delta_str += ", "
            delta_str += "]"
            print("║ " + delta_str + " " * (box_width - 2 - len(delta_str)) + "║")
        
        # Calculate error for iterations after the first
        if i > 0:
            error = np.linalg.norm(x - all_x[i-1])
            error_str = f"error: {error:.6e}"
            print("║ " + error_str + " " * (box_width - 2 - len(error_str)) + "║")
        else:
            print("║ error: inf" + " " * (box_width - 13) + "║")
        
        # Add separator between iterations except the last one
        if i < n - 1:
            print("║" + "─" * (box_width - 2) + "║")
    
    # Box bottom
    print("═" * box_width)
    
    # Add a "Close" button at the bottom (just for visual effect)
    button_text = "Close"
    button_padding = (box_width - len(button_text)) // 2
    print(" " * button_padding + "\033[41m" + button_text + "\033[0m" + " " * (box_width - len(button_text) - button_padding))
    print()

def display_compact_results(all_x, all_fx, precision=4):
    """
    Display all iterations in a more compact box format.
    This is an alternative display function that shows less detail but fits more on one page.
    
    Parameters:
        all_x (list): List of all x values from iterations.
        all_fx (list): List of all function values from iterations.
        precision (int): Number of decimal places to display.
    """
    n = len(all_x)  # Number of iterations + 1
    iterations = n - 1
    
    # Get terminal width (default to 80 if can't determine)
    try:
        import shutil
        terminal_width = shutil.get_terminal_size().columns
    except:
        terminal_width = 80
    
    box_width = min(terminal_width, 80)
    
    # Create box top
    print("\n" + "═" * box_width)
    
    # Create title with red background (using ANSI escape codes)
    title = "ALL ITERATIONS"
    title_padding = (box_width - len(title)) // 2
    print("\033[41m" + " " * title_padding + title + " " * (box_width - len(title) - title_padding) + "\033[0m")
    
    # Summary information
    print("║ Method: Newton-Raphson Method" + " " * (box_width - 29) + "║")
    print("║ Total Iterations: " + str(iterations) + " " * (box_width - 20 - len(str(iterations))) + "║")
    
    # Format final solution nicely
    final_x = all_x[-1]
    solution_str = "Final Solution: ["
    for i, val in enumerate(final_x):
        solution_str += f"x{i+1} = {val:.6f}"
        if i < len(final_x) - 1:
            solution_str += ", "
    solution_str += "]"
    
    # Add solution line with proper padding
    print("║ " + solution_str + " " * (box_width - 2 - len(solution_str)) + "║")
    
    # Add final error line
    error_str = f"Final Error: {np.linalg.norm(all_fx[-1]):.6e}"
    print("║ " + error_str + " " * (box_width - 2 - len(error_str)) + "║")
    
    # Separator
    print("║" + "═" * (box_width - 2) + "║")
    
    # Table header
    header = "║ Iter |"
    col_width = (box_width - 10) // (len(all_x[0]) * 2)  # Width for each x and F(x) column
    
    for i in range(len(all_x[0])):
        header += f" x{i+1}" + " " * (col_width - 2) + "|"
    for i in range(len(all_fx[0])):
        header += f" F{i+1}" + " " * (col_width - 2) + "|"
    header += " Error" + " " * (col_width - 5) + "║"
    
    print(header)
    print("║" + "─" * (box_width - 2) + "║")
    
    # Table rows
    for i in range(n):
        x = all_x[i]
        fx = all_fx[i]
        
        row = f"║ {i:4d} |"
        for val in x:
            row += f" {val:.{precision-2}f}" + " " * (col_width - precision - 1) + "|"
        for val in fx:
            row += f" {val:.{precision-2}f}" + " " * (col_width - precision - 1) + "|"
        
        if i > 0:
            error = np.linalg.norm(x - all_x[i-1])
            row += f" {error:.2e}" + " " * (col_width - 7) + "║"
        else:
            row += " inf" + " " * (col_width - 4) + "║"
        
        print(row)
    
    # Box bottom
    print("═" * box_width)
    
    # Add a "Close" button at the bottom (just for visual effect)
    button_text = "Close"
    button_padding = (box_width - len(button_text)) // 2
    print(" " * button_padding + "\033[41m" + button_text + "\033[0m" + " " * (box_width - len(button_text) - button_padding))
    print()
