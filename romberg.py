import numpy as np
from utils.parser import parse_function

def romberg_integration(f_str: str, a: float, b: float, n: int = None, tol: float = 1e-6, max_iter: int = 20) -> dict:

    try:
        f = parse_function(f_str)
        h = b - a
        R = np.zeros((max_iter, max_iter))
        R[0, 0] = 0.5 * h * (f(a) + f(b))

        x_points = np.linspace(a, b, 100)
        y_points = np.array([f(x) for x in x_points])
        points = list(zip(x_points.tolist(), y_points.tolist()))

        for i in range(1, max_iter):
           
            h /= 2
            total = 0
            for k in range(1, 2**i, 2):
                total += f(a + k * h)
            R[i, 0] = 0.5 * R[i-1, 0] + h * total

            for j in range(1, i+1):
                R[i, j] = R[i, j-1] + (R[i, j-1] - R[i-1, j-1]) / (4**j - 1)

            if i > 0 and abs(R[i, i] - R[i-1, i-1]) < tol:
                return {
                    'integral': float(R[i, i]),
                    'error': float(abs(R[i, i] - R[i-1, i-1])),
                    'iterations': i+1,
                    'richardson_table': R[:i+1, :i+1].tolist(),
                    'converged': True,
                    'method': 'Romberg Integration',
                    'points': points
                }

        return {
            'integral': float(R[-1, -1]),
            'error': float(abs(R[-1, -1] - R[-2, -2])),
            'iterations': max_iter,
            'richardson_table': R.tolist(),
            'converged': False,
            'method': 'Romberg Integration',
            'points': points
        }

    except Exception as e:
        return {
            'integral': None,
            'error': f"Integration failed: {str(e)}",
            'converged': False
        }
