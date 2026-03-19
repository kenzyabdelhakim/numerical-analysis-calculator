from sympy import symbols, lambdify
from sympy.parsing.sympy_parser import (
    parse_expr, standard_transformations,
    implicit_multiplication_application
)
import re
import traceback
from typing import List, Callable
import numpy as np

def parse_function(expr_str):
    """
    Parse a function expression with a single variable x into a callable function.
    
    Parameters:
        expr_str (str): Mathematical expression as a string.
        
    Returns:
        function: Callable function that evaluates the expression.
    """
    # Use sympy to parse the expression more robustly
    x = symbols('x')
    transformations = (standard_transformations + (implicit_multiplication_application,))
    
    try:
        # Replace ^ with ** for exponentiation
        expr_str = expr_str.replace('^', '**')
        
        # Parse the expression
        expr = parse_expr(expr_str, transformations=transformations)
        
        # Create a lambda function
        f = lambdify(x, expr, modules=['numpy', 'math'])
        
        return f
    except Exception as e:
        print(f"Error parsing function: {str(e)}")
        traceback.print_exc()
        raise ValueError(f"Could not parse function: {str(e)}")

def parse_function_with_vars(expr, var_names):
    """
    Parse a function expression into a callable function.
    
    Parameters:
        expr (str): Mathematical expression as a string.
        var_names (str or list): Variable name or list of variable names.
        
    Returns:
        function: Callable function that evaluates the expression.
    """
    if isinstance(var_names, str):
        var_names = [var_names]
    
    # Replace ^ with ** for exponentiation
    expr = expr.replace('^', '**')
    
    # Handle common mathematical functions
    expr = expr.replace('sin', 'np.sin')
    expr = expr.replace('cos', 'np.cos')
    expr = expr.replace('tan', 'np.tan')
    expr = expr.replace('exp', 'np.exp')
    expr = expr.replace('log', 'np.log')
    expr = expr.replace('ln', 'np.log')
    expr = expr.replace('pi', 'np.pi')
    
    # Create a function that takes variable values as arguments
    def f(**kwargs):
        for var in var_names:
            if var not in kwargs:
                raise ValueError(f"Missing value for variable '{var}'")
        
        # Replace variable names in the expression with their values
        expr_evaluated = expr
        for var, value in kwargs.items():
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(var) + r'\b'
            expr_evaluated = re.sub(pattern, str(value), expr_evaluated)
        
        # Evaluate the expression
        return eval(expr_evaluated)
    
    return f

def parse_functions(function_strs: List[str], var_names: List[str]) -> List[Callable]:
    """
    Parse multiple mathematical expressions with multiple variables
    and return callable functions.

    Parameters:
        function_strs: List of string representations of mathematical expressions
        var_names: List of variable names used in the expressions

    Returns:
        List of callable functions that evaluate the expressions
    """
    try:
        # Replace ^ with ** for exponentiation
        function_strs = [f.replace('^', '**') for f in function_strs]

        # Handle expressions like (x1)^2 -> (x1)**2
        function_strs = [re.sub(r'\(([^\)]+)\)\^(\d+)', r'(\1)**\2', f_str) for f_str in function_strs]
        
        # Add explicit multiplication for constants next to variables
        for i, f_str in enumerate(function_strs):
            for var in var_names:
                # Match digit followed by variable
                function_strs[i] = re.sub(r'(\d)(' + re.escape(var) + r')', r'\1*\2', f_str)
                
                # Handle constants in brackets followed by variables
                function_strs[i] = re.sub(r'(\([0-9.]+\))(' + re.escape(var) + r')', r'\1*\2', f_str)

        # Handle sqrt() function
        sqrt_pattern = r'sqrt\s*\((.*?)\)'
        for i, expr_str in enumerate(function_strs):
            while re.search(sqrt_pattern, expr_str):
                match = re.search(sqrt_pattern, expr_str)
                if match:
                    inner_expr = match.group(1)
                    expr_str = expr_str.replace(f"sqrt({inner_expr})", f"({inner_expr})**(1/2)")
            function_strs[i] = expr_str

        # Create symbols for each variable
        sym_vars = symbols(var_names)
        if len(var_names) == 1:
            sym_vars = [sym_vars]  # Ensure it's a list for consistent handling

        # Parse each function
        transformations = (standard_transformations +
                         (implicit_multiplication_application,))

        parsed_funcs = []
        for expr_str in function_strs:
            expr = parse_expr(expr_str, transformations=transformations)
            func = lambdify(sym_vars, expr, modules=['numpy', 'math'])
            parsed_funcs.append(func)

        return parsed_funcs
    except Exception as e:
        print(f"Error parsing functions: {str(e)}")
        traceback.print_exc()
        raise ValueError(f"Could not parse functions: {str(e)}")
