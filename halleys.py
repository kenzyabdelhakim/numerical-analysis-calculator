import numpy as np
from utils.parser import parse_function

def halleys_method(f_str, x0, tol=1e-6, max_iter=100, h=1e-5):
    """
    Halley's method for finding roots of nonlinear equations with automatic derivative calculation.

    Parameters:
        f_str (str): String representation of the function whose root is to be found.
        x0 (float): Initial guess.
        tol (float): Tolerance for convergence (default: 1e-6).
        max_iter (int): Maximum number of iterations (default: 100).
        h (float): Step size for numerical derivatives (default: 1e-5).

    Returns:
        dict: Dictionary containing the root, iterations, error, and other information.
    """
    try:
        # Parse the function string
        f = parse_function(f_str)

        def numerical_df(x):
            """Compute first derivative using central difference"""
            return (f(x + h) - f(x - h)) / (2 * h)

        def numerical_ddf(x):
            """Compute second derivative using central difference"""
            return (f(x + h) - 2*f(x) + f(x - h)) / (h**2)

        iterations_data = []

        x = x0
        for iterations in range(1, max_iter + 1):
            fx = f(x)
            dfx = numerical_df(x)
            ddfx = numerical_ddf(x)

            denominator = 2 * dfx**2 - fx * ddfx
            if abs(denominator) < 1e-15:  # Prevent division by zero
                return {
                    'root': x,
                    'iterations': iterations,
                    'error': float('inf'),
                    'success': False,
                    'message': "Division by zero. Method failed.",
                    'iterations_data': iterations_data
                }

            delta = (2 * fx * dfx) / denominator
            x_new = x - delta

            error = abs(x_new - x)

            # Store iteration data
            iterations_data.append({
                'x': x,
                'f(x)': fx,
                'f\'(x)': dfx,
                'f\'\'(x)': ddfx,
                'delta': delta,
                'x_new': x_new,
                'error': error
            })

            if error < tol:
                return {
                    'root': x_new,
                    'iterations': iterations,
                    'error': error,
                    'success': True,
                    'message': f"Converged after {iterations} iterations.",
                    'iterations_data': iterations_data
                }

            x = x_new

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
            'message': f"Halley's method failed: {str(e)}",
            'iterations_data': []
        }