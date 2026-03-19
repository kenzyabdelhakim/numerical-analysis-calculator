import numpy as np
from utils.parser import parse_function  # Reuse your existing parser

def lagrange_interpolation(x_points: list, y_points: list):
    
    n = len(x_points)
    x = np.array(x_points)
    y = np.array(y_points)
    
    def basis_poly(j):
       
        def L_j(x_val):
            result = 1.0
            for m in range(n):
                if m != j:
                    result *= (x_val - x[m]) / (x[j] - x[m])
            return result
        return L_j
    
   
    basis_polynomials = [basis_poly(j) for j in range(n)]
    
    
    def interpolant(x_val):
        return sum(y[j] * basis_polynomials[j](x_val) for j in range(n))
    
   
    expr_terms = []
    for j in range(n):
        term = f"{y[j]:.4f}"
        for m in range(n):
            if m != j:
                term += f" * (x - {x[m]:.4f})/{x[j] - x[m]:.4f}"
        expr_terms.append(term)
    expression = " + ".join(expr_terms)
    
    return {
        'polynomial': interpolant,
        'expression': expression,
        'basis_polynomials': basis_polynomials,
        'method': 'Lagrange Interpolation'
    }
