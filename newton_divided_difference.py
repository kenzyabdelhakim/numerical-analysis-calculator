import numpy as np
from utils.parser import parse_function

def newton_divided_difference(x_points: list, y_points: list):
    
    n = len(x_points)
    x = np.array(x_points)
    y = np.array(y_points)
    
    dd_table = np.zeros((n, n))
    dd_table[:, 0] = y
    
    for j in range(1, n):
        for i in range(n - j):
            dd_table[i, j] = (dd_table[i+1, j-1] - dd_table[i, j-1]) / (x[i+j] - x[i])
    
    coefficients = dd_table[0, :]
    

    def interpolant(x_val):
        result = coefficients[0]
        product = 1.0
        
        for i in range(1, n):
            product *= (x_val - x[i-1])
            result += coefficients[i] * product
            
        return result
    
   
    expr_terms = [f"{coefficients[0]:.4f}"]
    
    for i in range(1, n):
        term = f"{coefficients[i]:.4f}"
        for j in range(i):
            term += f" * (x - {x[j]:.4f})"
        expr_terms.append(term)
    
    expression = " + ".join(expr_terms)
    
    return {
        'polynomial': interpolant,
        'expression': expression,
        'coefficients': coefficients.tolist(),
        'method': 'Newton Divided Difference'
    }
