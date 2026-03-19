import numpy as np
from utils.parser import parse_function

def trapezoidal_rule(f_str: str, a: float, b: float, n: int = 100) -> dict:
   
    try:
        f = parse_function(f_str)
        x = np.linspace(a, b, n+1)
        y = np.array([f(xi) for xi in x])
        
        h = (b - a) / n
        integral = h * (0.5*y[0] + 0.5*y[-1] + np.sum(y[1:-1]))
         
        if n >= 2:
            ddf = (y[2:] - 2*y[1:-1] + y[:-2]) / (h**2)  
            max_ddf = np.max(np.abs(ddf))
            error = -(b-a)/12 * h**2 * max_ddf
        else:
            error = float('nan')
        
        return {
            'integral': float(integral),
            'n': n,
            'error_estimate': float(error),
            'points': list(zip(x.tolist(), y.tolist()))
        }
    
    except Exception as e:
        return {
            'integral': None,
            'error': f"Integration failed: {str(e)}"
        }
