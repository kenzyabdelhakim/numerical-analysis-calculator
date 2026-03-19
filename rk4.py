import numpy as np
from utils.parser import parse_function

def rk4_method(f_str: str, y0: float, t0: float, tf: float, h: float) -> dict:
    """
    Runge-Kutta 4th order method for solving initial value problems of the form:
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
        
        # RK4 method iteration
        for i in range(1, n_steps):
            k1 = f(t[i-1], y[i-1])
            k2 = f(t[i-1] + h/2, y[i-1] + h*k1/2)
            k3 = f(t[i-1] + h/2, y[i-1] + h*k2/2)
            k4 = f(t[i-1] + h, y[i-1] + h*k3)
            
            y[i] = y[i-1] + h * (k1 + 2*k2 + 2*k3 + k4) / 6
        
        # Create a list of solution points for plotting
        solution_points = list(zip(t.tolist(), y.tolist()))
        
        return {
            'solution': y.tolist(),
            'time_points': t.tolist(),
            'solution_points': solution_points,
            'initial_value': y0,
            'step_size': h,
            'method': 'Runge-Kutta 4th Order (RK4)'
        }
    
    except Exception as e:
        return {
            'solution': None,
            'error': f"RK4 method failed: {str(e)}"
        }
