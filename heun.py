import numpy as np
from utils.parser import parse_function

def heun_method(f_str: str, y0: float, t0: float, tf: float, h: float) -> dict:
    """
    Heun's method (Modified Euler's method) for solving initial value problems of the form:
    dy/dt = f(t, y), y(t0) = y0
    
    Parameters:
        f_str (str): String representation of the function f(t, y)
        y0 (float): Initial value of y at t0
        t0 (float): Initial time
        tf (float): Final time
        h (float): Step size
        
    Returns:
        dict: Dictionary containing the solution points and other information
    """
    try:
        # Parse the function string to get a callable function
        # The function should accept two arguments: t and y
        def f(t, y):
            # Create a function that takes two arguments (t, y)
            f_parsed = parse_function(f_str, ['t', 'y'])
            return f_parsed(t, y)
        
        # Calculate the number of steps
        n_steps = int((tf - t0) / h) + 1
        
        # Initialize arrays to store the solution
        t = np.linspace(t0, tf, n_steps)
        y = np.zeros(n_steps)
        y[0] = y0
        
        # Heun's method iteration
        for i in range(1, n_steps):
            # Predictor (Euler step)
            k1 = f(t[i-1], y[i-1])
            y_pred = y[i-1] + h * k1
            
            # Corrector
            k2 = f(t[i], y_pred)
            y[i] = y[i-1] + h * (k1 + k2) / 2
        
        # Create a list of solution points for plotting
        solution_points = list(zip(t.tolist(), y.tolist()))
        
        return {
            'solution': y.tolist(),
            'time_points': t.tolist(),
            'solution_points': solution_points,
            'initial_value': y0,
            'step_size': h,
            'method': 'Heun Method (Modified Euler)'
        }
    
    except Exception as e:
        return {
            'solution': None,
            'error': f"Heun's method failed: {str(e)}"
        }
