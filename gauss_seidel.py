import numpy as np

def gauss_seidel_method(A, b, x0=None, tol=1e-6, max_iter=1000):
    """
    Gauss-Seidel method for solving systems of linear equations Ax = b.

    Parameters:
        A (numpy.ndarray): Coefficient matrix (n x n).
        b (numpy.ndarray): Right-hand side vector (n x 1).
        x0 (numpy.ndarray): Initial guess (n x 1). If None, uses zero vector.
        tol (float): Tolerance for convergence.
        max_iter (int): Maximum number of iterations.

    Returns:
        dict: Dictionary containing the solution vector, iterations, error, and other information
    """
    try:
        n = len(b)
        if x0 is None:
            x0 = np.zeros_like(b)

        x = x0.copy()
        iterations_data = []

        for iterations in range(1, max_iter + 1):
            x_old = x.copy()
            for i in range(n):
                sigma = np.dot(A[i, :i], x[:i]) + np.dot(A[i, i+1:], x_old[i+1:])
                x[i] = (b[i] - sigma) / A[i, i]

            error = np.linalg.norm(x - x_old)

            # Store iteration data
            iterations_data.append({
                'iteration': iterations,
                'x_old': x_old.tolist(),
                'x': x.tolist(),
                'error': error
            })

            if error < tol:
                return {
                    'solution': x.tolist(),
                    'iterations': iterations,
                    'error': error,
                    'converged': True,
                    'message': f"Converged after {iterations} iterations.",
                    'iterations_data': iterations_data
                }

        return {
            'solution': x.tolist(),
            'iterations': max_iter,
            'error': error,
            'converged': False,
            'message': f"Maximum iterations ({max_iter}) reached.",
            'iterations_data': iterations_data
        }

    except Exception as e:
        return {
            'solution': None,
            'iterations': 0,
            'error': None,
            'converged': False,
            'message': f"Method failed: {str(e)}",
            'iterations_data': []
        }