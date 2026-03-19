from utils.parser import parse_function
import numpy as np

def fixed_point(f_str, x0, tol=1e-6, max_iter=100):
    """
    Fixed Point Iteration method for solving x = g(x).

    Parameters:
        f_str (str): String representation of the function g(x) such that x = g(x) at the fixed point.
        x0 (float): Initial guess.
        tol (float): Tolerance for stopping criterion.
        max_iter (int): Maximum number of iterations.

    Returns:
        dict: A dictionary containing the results.
    """
    try:
        # Parse the function string to get a callable function
        g = parse_function(f_str)

        # Convert inputs to float to ensure proper calculation
        x0 = float(x0)

        iterations_data = []
        x_prev = x0

        for i in range(max_iter):
            try:
                x_next = g(x_prev)

                # Check for overflow or very large values
                if not np.isfinite(x_next) or abs(x_next) > 1e50:
                    return {
                        'root': None,
                        'iterations': i+1,
                        'error': float('inf'),
                        'success': False,
                        'message': f"Diverged at iteration {i+1}. Result too large.",
                        'iterations_data': iterations_data
                    }

                error = abs(x_next - x_prev)

                iterations_data.append({
                    'x_prev': x_prev,
                    'x_next': x_next,
                    'error': error
                })

                if error < tol:
                    return {
                        'root': x_next,
                        'iterations': i+1,
                        'error': error,
                        'success': True,
                        'message': f"Converged after {i+1} iterations.",
                        'iterations_data': iterations_data
                    }

                x_prev = x_next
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
            'root': x_prev,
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
