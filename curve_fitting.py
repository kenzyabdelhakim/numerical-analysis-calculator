import numpy as np
from utils.parser import parse_function

def curve_fit(x_data, y_data, fit_type='polynomial', degree=2):
    x = np.array(x_data)
    y = np.array(y_data)

    if fit_type == 'exponential':
        return _exponential_fit(x, y)
    else:
        return _polynomial_fit(x, y, degree)

def _polynomial_fit(x, y, degree):
    coeffs = np.polyfit(x, y, degree)[::-1]  

    terms = []
    for power, coef in enumerate(coeffs):
        if power == 0:
            terms.append(f"{coef:.4f}")
        elif power == 1:
            terms.append(f"{coef:.4f}x")
        else:
            terms.append(f"{coef:.4f}x^{power}")
    equation = " + ".join(reversed(terms))

    y_pred = np.polyval(coeffs[::-1], x)
    ss_res = np.sum((y - y_pred)**2)
    ss_tot = np.sum((y - np.mean(y))**2)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0

    return {
        'type': 'polynomial',
        'degree': degree,
        'coefficients': coeffs.tolist(),
        'equation': f"y = {equation}",
        'r_squared': r_squared,
        'predict_func': lambda x_new: np.polyval(coeffs[::-1], x_new)
    }

def _exponential_fit(x, y):

    try:
        y_log = np.log(y)
        coeffs = np.polyfit(x, y_log, 1)[::-1]
        a = np.exp(coeffs[1])
        b = coeffs[0]
        
        y_pred = a * np.exp(b * x)
        ss_res = np.sum((y - y_pred)**2)
        ss_tot = np.sum((y - np.mean(y))**2)
        r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0

        return {
            'type': 'exponential',
            'coefficients': [a, b],
            'equation': f"y = {a:.4f}e^({b:.4f}x)",
            'r_squared': r_squared,
            'predict_func': lambda x_new: a * np.exp(b * x_new)
        }
    except:
        return None

# Keep these for backward compatibility
def least_squares_fit(x_data, y_data, degree=1):
    """Polynomial curve fitting using least squares regression (legacy function)"""
    result = curve_fit(x_data, y_data, fit_type='polynomial', degree=degree)
    # Convert to old format for compatibility
    result['polynomial_str'] = result['equation'].replace('y = ', '')
    return result

def exponential_fit(x_data, y_data):
    """Exponential curve fitting (legacy function)"""
    result = curve_fit(x_data, y_data, fit_type='exponential')
    if result:
        # Convert to old format for compatibility
        result['equation_str'] = result['equation'].replace('y = ', '')
    return result
