import numpy as np
from utils.parser import parse_function

def gaussian_quadrature(f_str: str, a: float, b: float, n_points: int = 5) -> dict:
  
    # Pre-computed Gauss-Legendre quadrature points and weights for interval [-1, 1]
    QUAD_RULES = {
        1: {'points': [0.0], 'weights': [2.0]},
        2: {'points': [-0.5773502692, 0.5773502692], 'weights': [1.0, 1.0]},
        3: {'points': [-0.7745966692, 0.0, 0.7745966692], 
            'weights': [0.5555555556, 0.8888888889, 0.5555555556]},
        4: {'points': [-0.8611363116, -0.3399810436, 0.3399810436, 0.8611363116],
            'weights': [0.3478548451, 0.6521451549, 0.6521451549, 0.3478548451]},
        5: {'points': [-0.9061798459, -0.5384693101, 0.0, 0.5384693101, 0.9061798459],
            'weights': [0.2369268851, 0.4786286705, 0.5688888889, 0.4786286705, 0.2369268851]},
        6: {'points': [-0.9324695142, -0.6612093865, -0.2386191861, 0.2386191861, 0.6612093865, 0.9324695142],
            'weights': [0.1713244924, 0.3607615730, 0.4679139346, 0.4679139346, 0.3607615730, 0.1713244924]},
        7: {'points': [-0.9491079123, -0.7415311856, -0.4058451514, 0.0, 0.4058451514, 0.7415311856, 0.9491079123],
            'weights': [0.1294849662, 0.2797053915, 0.3818300505, 0.4179591837, 0.3818300505, 0.2797053915, 0.1294849662]},
        8: {'points': [-0.9602898565, -0.7966664774, -0.5255324099, -0.1834346425, 0.1834346425, 0.5255324099, 0.7966664774, 0.9602898565],
            'weights': [0.1012285363, 0.2223810345, 0.3137066459, 0.3626837834, 0.3626837834, 0.3137066459, 0.2223810345, 0.1012285363]}
    }

    try:
        f = parse_function(f_str)
        
        # Get quadrature rule
        if n_points not in QUAD_RULES:
            n_points = min(max(n_points, 1), 8)  # Clamp to supported range
            print(f"Using {n_points} points (maximum supported)")
            
        rule = QUAD_RULES[n_points]
        points = np.array(rule['points'])
        weights = np.array(rule['weights'])
        
        # Transform from [-1, 1] to [a, b]
        x = 0.5 * (b - a) * points + 0.5 * (a + b)
        w = 0.5 * (b - a) * weights
        
        # Generate points for plotting
        x_plot = np.linspace(a, b, 100)
        y_plot = np.array([f(xi) for xi in x_plot])
        plot_points = list(zip(x_plot.tolist(), y_plot.tolist()))
        
        # Compute integral
        y_values = np.array([f(xi) for xi in x])
        integral = np.sum(w * y_values)
        
        # Error estimate (compare with lower-order rule)
        if n_points > 1:
            lower_result = gaussian_quadrature(f_str, a, b, n_points-1)
            error_est = abs(integral - lower_result['integral'])
        else:
            error_est = float('nan')
        
        return {
            'integral': float(integral),
            'error_estimate': float(error_est),
            'points': plot_points,
            'quadrature_points': list(zip(x.tolist(), y_values.tolist(), w.tolist())),
            'method': f'Gaussian Quadrature ({n_points} points)'
        }
        
    except Exception as e:
        return {
            'integral': None,
            'error': f"Integration failed: {str(e)}"
        }
