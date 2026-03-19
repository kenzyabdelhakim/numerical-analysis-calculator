import numpy as np
from utils.parser import parse_function

def forward_difference(f_str, x, h=1e-5):
    """
    Forward difference approximation of the derivative.
    
    Parameters:
        f_str (str): String representation of the function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        dict: Dictionary containing the derivative value and other information.
    """
    try:
        f = parse_function(f_str)
        derivative = (f(x + h) - f(x)) / h
        
        # Estimate error (using second derivative)
        if h > 1e-10:  # Avoid too small h for second derivative
            # Approximate second derivative
            f_x = f(x)
            f_xph = f(x + h)
            f_x2ph = f(x + 2*h)
            second_deriv = (f_x2ph - 2*f_xph + f_x) / (h**2)
            error_estimate = abs(0.5 * h * second_deriv)
        else:
            error_estimate = float('nan')
        
        return {
            'derivative': derivative,
            'x': x,
            'h': h,
            'f(x)': f(x),
            'f(x+h)': f(x + h),
            'error_estimate': error_estimate,
            'method': 'Forward Difference'
        }
    
    except Exception as e:
        return {
            'derivative': None,
            'error': f"Differentiation failed: {str(e)}"
        }

def backward_difference(f_str, x, h=1e-5):
    """
    Backward difference approximation of the derivative.
    
    Parameters:
        f_str (str): String representation of the function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        dict: Dictionary containing the derivative value and other information.
    """
    try:
        f = parse_function(f_str)
        derivative = (f(x) - f(x - h)) / h
        
        # Estimate error (using second derivative)
        if h > 1e-10:  # Avoid too small h for second derivative
            # Approximate second derivative
            f_x = f(x)
            f_xmh = f(x - h)
            f_x2mh = f(x - 2*h)
            second_deriv = (f_x - 2*f_xmh + f_x2mh) / (h**2)
            error_estimate = abs(0.5 * h * second_deriv)
        else:
            error_estimate = float('nan')
        
        return {
            'derivative': derivative,
            'x': x,
            'h': h,
            'f(x)': f(x),
            'f(x-h)': f(x - h),
            'error_estimate': error_estimate,
            'method': 'Backward Difference'
        }
    
    except Exception as e:
        return {
            'derivative': None,
            'error': f"Differentiation failed: {str(e)}"
        }

def central_difference(f_str, x, h=1e-5):
    """
    Central difference approximation of the derivative.
    
    Parameters:
        f_str (str): String representation of the function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        dict: Dictionary containing the derivative value and other information.
    """
    try:
        f = parse_function(f_str)
        derivative = (f(x + h) - f(x - h)) / (2 * h)
        
        # Estimate error (using fourth derivative)
        if h > 1e-8:  # Avoid too small h for higher derivatives
            # Approximate fourth derivative using central differences
            f_xp2h = f(x + 2*h)
            f_xph = f(x + h)
            f_x = f(x)
            f_xmh = f(x - h)
            f_xm2h = f(x - 2*h)
            fourth_deriv = (f_xp2h - 4*f_xph + 6*f_x - 4*f_xmh + f_xm2h) / (h**4)
            error_estimate = abs((h**2)/6 * fourth_deriv)
        else:
            error_estimate = float('nan')
        
        return {
            'derivative': derivative,
            'x': x,
            'h': h,
            'f(x+h)': f(x + h),
            'f(x-h)': f(x - h),
            'error_estimate': error_estimate,
            'method': 'Central Difference'
        }
    
    except Exception as e:
        return {
            'derivative': None,
            'error': f"Differentiation failed: {str(e)}"
        }

def three_point_forward(f_str, x, h=1e-5):
    """
    3-point forward difference approximation of the derivative.
    
    Parameters:
        f_str (str): String representation of the function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        dict: Dictionary containing the derivative value and other information.
    """
    try:
        f = parse_function(f_str)
        derivative = (-3*f(x) + 4*f(x + h) - f(x + 2*h)) / (2 * h)
        
        # Estimate error (using third derivative)
        if h > 1e-8:  # Avoid too small h for higher derivatives
            # Approximate third derivative
            f_x = f(x)
            f_xph = f(x + h)
            f_x2ph = f(x + 2*h)
            f_x3ph = f(x + 3*h)
            third_deriv = (f_x3ph - 3*f_x2ph + 3*f_xph - f_x) / (h**3)
            error_estimate = abs((h**2)/3 * third_deriv)
        else:
            error_estimate = float('nan')
        
        return {
            'derivative': derivative,
            'x': x,
            'h': h,
            'f(x)': f(x),
            'f(x+h)': f(x + h),
            'f(x+2h)': f(x + 2*h),
            'error_estimate': error_estimate,
            'method': '3-Point Forward Difference'
        }
    
    except Exception as e:
        return {
            'derivative': None,
            'error': f"Differentiation failed: {str(e)}"
        }

def three_point_backward(f_str, x, h=1e-5):
    """
    3-point backward difference approximation of the derivative.
    
    Parameters:
        f_str (str): String representation of the function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        dict: Dictionary containing the derivative value and other information.
    """
    try:
        f = parse_function(f_str)
        derivative = (3*f(x) - 4*f(x - h) + f(x - 2*h)) / (2 * h)
        
        # Estimate error (using third derivative)
        if h > 1e-8:  # Avoid too small h for higher derivatives
            # Approximate third derivative
            f_x = f(x)
            f_xmh = f(x - h)
            f_x2mh = f(x - 2*h)
            f_x3mh = f(x - 3*h)
            third_deriv = (f_x - 3*f_xmh + 3*f_x2mh - f_x3mh) / (h**3)
            error_estimate = abs((h**2)/3 * third_deriv)
        else:
            error_estimate = float('nan')
        
        return {
            'derivative': derivative,
            'x': x,
            'h': h,
            'f(x)': f(x),
            'f(x-h)': f(x - h),
            'f(x-2h)': f(x - 2*h),
            'error_estimate': error_estimate,
            'method': '3-Point Backward Difference'
        }
    
    except Exception as e:
        return {
            'derivative': None,
            'error': f"Differentiation failed: {str(e)}"
        }
