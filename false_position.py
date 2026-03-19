from utils.parser import parse_function

def false_position(f_str, a, b, tol=1e-6, max_iter=100):
    """
    False Position (Regula Falsi) method for finding roots of a function.

    Parameters:
        f_str: String representation of the function
        a, b: Interval endpoints
        tol: Tolerance for convergence
        max_iter: Maximum number of iterations

    Returns:
        Dictionary containing the root, number of iterations, error, and success status
    """
    # Parse the function string to get a callable function
    f = parse_function(f_str)

    iterations_data = []

    # Convert inputs to float to ensure proper calculation
    a, b = float(a), float(b)

    # Check if the function has opposite signs at the endpoints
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
        # Recalculate function values at endpoints
        fa = f(a)
        fb = f(b)

        # Calculate the false position point
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        error = abs(fc)

        iterations_data.append({
            'a': a,
            'b': b,
            'c': c,
            'f(a)': fa,
            'f(b)': fb,
            'f(c)': fc,
            'error': error
        })

        if error < tol or fc == 0:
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
        else:
            a = c

    return {
        'root': c,
        'iterations': max_iter,
        'error': error,
        'success': False,
        'message': f"Maximum iterations ({max_iter}) reached.",
        'iterations_data': iterations_data
    }