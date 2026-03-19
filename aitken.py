from utils.parser import parse_function

def aitkens_delta2(f_str, x0, tol=1e-6, max_iter=100):
    """
    Aitken's Δ² process for accelerating convergence of a sequence.

    Parameters:
        f_str (str): String representation of the iteration function g(x)
        x0 (float): Initial guess
        tol (float): Tolerance for convergence
        max_iter (int): Maximum number of iterations

    Returns:
        dict: Dictionary containing the limit, iterations, error, and other information
    """
    try:
        # Parse the function string
        g = parse_function(f_str)

        iterations_data = []

        # Initial terms
        x_terms = [x0]
        x1 = g(x0)
        x_terms.append(x1)
        x2 = g(x1)
        x_terms.append(x2)

        # Add initial iterations to data
        iterations_data.append({
            'x0': x0,
            'x1': x1,
            'x2': x2,
            'x_hat': None,
            'error': None
        })

        for i in range(3, max_iter + 1):
            # Aitken's Δ² transformation
            try:
                x_hat = x0 - (x1 - x0)**2 / (x2 - 2*x1 + x0)
                error = abs(x_hat - x0)

                iterations_data.append({
                    'x0': x0,
                    'x1': x1,
                    'x2': x2,
                    'x_hat': x_hat,
                    'error': error
                })

                if error < tol:
                    return {
                        'limit': x_hat,
                        'iterations': i,
                        'error': error,
                        'success': True,
                        'message': f"Converged after {i} iterations.",
                        'iterations_data': iterations_data,
                        'sequence': x_terms
                    }
            except ZeroDivisionError:
                return {
                    'limit': None,
                    'iterations': i,
                    'error': None,
                    'success': False,
                    'message': "Division by zero. Method failed.",
                    'iterations_data': iterations_data,
                    'sequence': x_terms
                }

            # Update the sequence
            x0, x1, x2 = x1, x2, g(x2)
            x_terms.append(x2)

        return {
            'limit': x2,
            'iterations': max_iter,
            'error': abs(x2 - x1),
            'success': False,
            'message': f"Maximum iterations ({max_iter}) reached.",
            'iterations_data': iterations_data,
            'sequence': x_terms
        }

    except Exception as e:
        return {
            'limit': None,
            'iterations': 0,
            'error': None,
            'success': False,
            'message': f"Method failed: {str(e)}",
            'iterations_data': []
        }