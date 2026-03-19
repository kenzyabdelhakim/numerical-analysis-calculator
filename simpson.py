import numpy as np
from utils.parser import parse_function

def simpsons_rule(f_str: str, a: float, b: float, n: int = 100) -> dict:

    try:

        # Simpson's rule requires an even number of intervals
        if n % 2 != 0:
            raise ValueError("Simpson's rule requires an even number of intervals.")

        f = parse_function(f_str)
        x = np.linspace(a, b, n+1)
        y = np.array([f(xi) for xi in x])
        h = (b - a) / n

        # Simpson's formula (1/3 rule)
        integral = h/3 * (y[0] + 4*np.sum(y[1:-1:2]) + 2*np.sum(y[2:-2:2]) + y[-1])

        # Error estimate (using fourth derivative)
        if n >= 4:
            # Numerical approximation of f''''(x)
            d4f = (y[4:] - 4*y[3:-1] + 6*y[2:-2] - 4*y[1:-3] + y[:-4]) / (h**4)
            max_d4f = np.max(np.abs(d4f))
            error = -(b-a)/180 * h**4 * max_d4f
        else:
            error = float('nan')

        return {
            'integral': float(integral),
            'n': n,
            'error_estimate': float(error),
            'points': list(zip(x.tolist(), y.tolist())),
            'method': 'Simpson\'s 1/3 Rule'
        }

    except Exception as e:
        return {
            'integral': None,
            'error': f"Integration failed: {str(e)}"
        }
