import numpy as np

def forward_difference(f, x, h=1e-5):
    """
    Forward difference approximation of the derivative.
    
    Parameters:
        f (function): Function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        float: Approximation of f'(x).
    """
    return (f(x + h) - f(x)) / h

def backward_difference(f, x, h=1e-5):
    """
    Backward difference approximation of the derivative.
    
    Parameters:
        f (function): Function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        float: Approximation of f'(x).
    """
    return (f(x) - f(x - h)) / h

def central_difference(f, x, h=1e-5):
    """
    Central difference approximation of the derivative.
    
    Parameters:
        f (function): Function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        float: Approximation of f'(x).
    """
    return (f(x + h) - f(x - h)) / (2 * h)

def three_point_forward(f, x, h=1e-5):
    """
    3-point forward difference approximation of the derivative.
    
    Parameters:
        f (function): Function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        float: Approximation of f'(x).
    """
    return (-3*f(x) + 4*f(x + h) - f(x + 2*h)) / (2 * h)

def three_point_backward(f, x, h=1e-5):
    """
    3-point backward difference approximation of the derivative.
    
    Parameters:
        f (function): Function to differentiate.
        x (float): Point at which to compute derivative.
        h (float): Step size.
        
    Returns:
        float: Approximation of f'(x).
    """
    return (3*f(x) - 4*f(x - h) + f(x - 2*h)) / (2 * h)