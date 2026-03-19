# numerical-analysis-calculator# Numerical Methods Library

This library provides implementations of various numerical methods for solving mathematical problems.

## Newton-Raphson Method for Systems of Nonlinear Equations

The Newton-Raphson method is a powerful iterative technique for solving systems of nonlinear equations. This implementation allows you to track and visualize all intermediate steps of the algorithm.

### Usage

```python
from methods.newton_raphson_system import newton_raphson_system, display_results

# Define your system of equations as a function that returns a numpy array
def F(x):
    return np.array([
        x[0]**2 + x[1]**2 - 4,  # First equation
        x[0]**2 - x[1]**2 - 1   # Second equation
    ])

# Define the Jacobian matrix of your system
def J(x):
    return np.array([
        [2*x[0], 2*x[1]],
        [2*x[0], -2*x[1]]
    ])

# Initial guess
x0 = np.array([1.0, 1.0])

# Solve the system
solution, iterations, all_x, all_fx = newton_raphson_system(
    F, J, x0, tol=1e-8, max_iter=20, verbose=True
)

# Display all iterations in a formatted way
display_results(all_x, all_fx)
```

### Running the Example

An example implementation is provided in `example_newton_system.py`:

```
python example_newton_system.py
```

This will solve a system of two nonlinear equations and display all iterations and the final solution.

### Features

- Handles systems of nonlinear equations of any size
- Returns all intermediate steps for detailed analysis
- Provides a formatted display of all iterations
- Includes error handling for singular Jacobian matrices
- Option to enable verbose output during execution

### Parameters

- `F(x)`: Function that returns the system output as a numpy array
- `J(x)`: Function that returns the Jacobian matrix
- `x0`: Initial guess as a numpy array
- `tol`: Tolerance for convergence (default: 1e-6)
- `max_iter`: Maximum number of iterations (default: 100)
- `verbose`: Whether to print information during execution (default: False) 
