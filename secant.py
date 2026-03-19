from utils.parser import parse_function
import numpy as np

def secant(f_str, x0, x1, tol=1e-6, max_iter=100):
    """
    Secant method for finding roots of a function.

    Parameters:
        f_str (str): String representation of the function.
        x0 (float): First initial guess.
        x1 (float): Second initial guess.
        tol (float): Tolerance for stopping criterion.
        max_iter (int): Maximum number of iterations.

    Returns:
        dict: A dictionary containing the results.
    """
    try:
        # Parse the function string to get a callable function
        f = parse_function(f_str)

        # Convert inputs to float
        x0, x1 = float(x0), float(x1)

        iterations_data = []

        for i in range(max_iter):
            try:
                fx0 = f(x0)
                fx1 = f(x1)

                if abs(fx1 - fx0) < 1e-10:
                    return {
                        'root': None,
                        'iterations': i+1,
                        'error': None,
                        'success': False,
                        'message': "Division by near-zero value. Method failed.",
                        'iterations_data': iterations_data
                    }

                x_new = x1 - fx1 * (x1 - x0) / (fx1 - fx0)

                # Check for overflow or very large values
                if not np.isfinite(x_new) or abs(x_new) > 1e50:
                    return {
                        'root': None,
                        'iterations': i+1,
                        'error': float('inf'),
                        'success': False,
                        'message': f"Diverged at iteration {i+1}. Result too large.",
                        'iterations_data': iterations_data
                    }

                error = abs(x_new - x1)

                iterations_data.append({
                    'x0': x0,
                    'x1': x1,
                    'f(x0)': fx0,
                    'f(x1)': fx1,
                    'x_new': x_new,
                    'error': error
                })

                if error < tol:
                    return {
                        'root': x_new,
                        'iterations': i+1,
                        'error': error,
                        'success': True,
                        'message': f"Converged after {i+1} iterations.",
                        'iterations_data': iterations_data
                    }

                x0, x1 = x1, x_new
            except Exception as e:
                return {
                    'root': None,
                    'iterations': i+1,
                    'error': None,
                    'success': False,
                    'message': f"Error at iteration {i+1}: {str(e)}",
                    'iterations_data': iterations_data
                }

        return {
            'root': x_new,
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
            'message': f"Error: {str(e)}",
            'iterations_data': []
        }
