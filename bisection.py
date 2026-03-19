from utils.parser import parse_function

def bisection(f_str, a, b, tol=1e-6, max_iter=100):
    """
    Bisection method for finding a root of f(x) = 0 in the interval [a, b].

    Parameters:
        f_str (str): String representation of the function whose root is to be found.
        a (float): Left endpoint of the interval.
        b (float): Right endpoint of the interval.
        tol (float): Tolerance for stopping criterion.
        max_iter (int): Maximum number of iterations.

    Returns:
        dict: A dictionary containing:
            - 'root': The estimated root.
            - 'iterations': Number of iterations performed.
            - 'error': Final error estimate.
            - 'success': True if the method converged.
            - 'message': Description of the result.
            - 'iterations_data': List of iteration details.
    """
    try:
        # Convert string inputs to float if they're not already
        a = float(a)
        b = float(b)
        tol = float(tol)
        max_iter = int(max_iter)
        
        # Parse the function string
        f = parse_function(f_str)

        iterations_data = []

        fa = f(a)
        fb = f(b)

        if fa * fb >= 0:
            return {
                'root': None,
                'iterations': 0,
                'error': None,
                'success': False,
                'message': "Function must have opposite signs at endpoints.",
                'iterations_data': []
            }

        for i in range(max_iter):
            c = (a + b) / 2
            error = abs(b - a) / 2
            fc = f(c)

            iterations_data.append({
                'a': a,
                'b': b,
                'c': c,
                'f(a)': fa,
                'f(b)': fb,
                'f(c)': fc,
                'error': error
            })

            # Check for convergence
            if error < tol or abs(fc) < tol:  # Modified to check if f(c) is close to zero as well
                return {
                    'root': c,
                    'iterations': i+1,
                    'error': error,
                    'success': True,
                    'message': f"Converged after {i+1} iterations.",
                    'iterations_data': iterations_data
                }

            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc

        return {
            'root': (a + b) / 2,
            'iterations': max_iter,
            'error': abs(b - a) / 2,
            'success': False,
            'message': f"Maximum iterations ({max_iter}) reached.",
            'iterations_data': iterations_data
        }

    except ValueError as e:
        return {
            'root': None,
            'iterations': 0,
            'error': None,
            'success': False,
            'message': f"Invalid input: {str(e)}",
            'iterations_data': []
        }
    except Exception as e:
        return {
            'root': None,
            'iterations': 0,
            'error': None,
            'success': False,
            'message': f"Bisection method failed: {str(e)}",
            'iterations_data': []
        }