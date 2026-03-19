def validate_inputs(method, inputs):

    try:
        # Common validations
        # Check for function or gx based on method
        if method in ["Fixed Point Method", "Aitken's Δ² Process"]:
            if not inputs.get('gx', '').strip():
                return {'valid': False, 'message': "Function g(x) cannot be empty."}
        elif method != "Newton-Raphson Method":  # Skip function check for Newton-Raphson Method
            if not inputs.get('function', '').strip():
                return {'valid': False, 'message': "Function cannot be empty."}

        try:
            tolerance = float(inputs['tolerance'])
            if tolerance <= 0:
                return {'valid': False, 'message': "Tolerance must be positive."}
        except ValueError:
            return {'valid': False, 'message': "Tolerance must be a number."}
        except KeyError:
            # Default tolerance if missing
            tolerance = 1e-6

        try:
            max_iter = int(inputs['max_iter'])
            if max_iter <= 0:
                return {'valid': False, 'message': "Max iterations must be positive."}
        except ValueError:
            return {'valid': False, 'message': f"Max iterations must be an integer, got '{inputs.get('max_iter', '')}'"}
        except KeyError:
            # Default max iterations if missing
            max_iter = 100

        # Method-specific validations
        validated = {
            'valid': True,
            'message': "",
            'tolerance': tolerance,
            'max_iter': max_iter
        }

        # Add the appropriate function field based on method
        if method in ["Fixed Point Method", "Aitken's Δ² Process"]:
            validated['gx'] = inputs['gx']
        elif method != "Newton-Raphson Method":  # Skip for Newton-Raphson Method
            validated['function'] = inputs.get('function', '')

        if method in ["Bisection Method", "False Position Method"]:
            try:
                a = float(inputs['a'])
                b = float(inputs['b'])
                if a >= b:
                    return {'valid': False, 'message': "a must be less than b."}
                validated.update({'a': a, 'b': b})
            except ValueError:
                return {'valid': False, 'message': "a and b must be numbers."}
            except KeyError:
                return {'valid': False, 'message': "Both endpoints a and b must be provided."}

        elif method in ["Fixed Point Method", "Aitken's Δ² Process"]:
            if not inputs['gx'].strip():
                return {'valid': False, 'message': "g(x) cannot be empty."}
            try:
                x0 = float(inputs['x0'])
                validated.update({'gx': inputs['gx'], 'x0': x0})
            except ValueError:
                return {'valid': False, 'message': "Initial guess must be a number."}

        elif method == "Halley's Method":
            try:
                x0 = float(inputs['x0'])
                validated.update({'x0': x0})
            except ValueError:
                return {'valid': False, 'message': "Initial guess must be a number."}

        elif method == "Secant Method":
            try:
                x0 = float(inputs['x0'])
                x1 = float(inputs['x1'])
                if x0 == x1:
                    return {'valid': False, 'message': "Initial guesses must be different."}
                validated.update({'x0': x0, 'x1': x1})
            except ValueError:
                return {'valid': False, 'message': "Initial guesses must be numbers."}

        elif method == "Newton-Raphson Method":
            # Check that system is provided
            if 'system' not in inputs or not inputs['system'].strip():
                return {'valid': False, 'message': "System equations cannot be empty."}
                
            # Check that initial guess is provided
            if not inputs.get('x0', '').strip():
                return {'valid': False, 'message': "Initial guess cannot be empty."}

            try:
                import ast
                # Try to parse the initial guess
                try:
                    x0_str = inputs['x0'].strip()
                    x0 = ast.literal_eval(x0_str)
                    if not isinstance(x0, (list, tuple)):
                        return {'valid': False, 'message': f"Initial guess '{x0_str}' must be a list or tuple in the format [x1, x2, ...]."}
                except (ValueError, SyntaxError) as e:
                    return {'valid': False, 'message': f"Invalid initial guess format: {str(e)}. Use format [x1, x2, ...]."}

                # Check that system has at least one equation
                system_text = inputs['system'].strip()
                if not system_text:
                    return {'valid': False, 'message': "System equations cannot be empty."}
                
                # Split by newlines and filter out empty lines
                system_lines = [line.strip() for line in system_text.split('\n') if line.strip()]
                if not system_lines:
                    return {'valid': False, 'message': "System equations cannot be empty."}
                
                # Ensure number of equations matches the size of initial guess
                if len(system_lines) != len(x0):
                    return {'valid': False, 'message': f"System has {len(system_lines)} equations but initial guess has {len(x0)} elements. They must match."}

                # Validate that each equation appears to be in the correct format
                for i, eq in enumerate(system_lines):
                    # Check if the equation contains at least one variable reference
                    has_variable = False
                    for j in range(len(x0)):
                        if f'x{j+1}' in eq:
                            has_variable = True
                            break
                    
                    if not has_variable:
                        return {'valid': False, 'message': f"Equation {i+1} ({eq}) does not contain any variables (x1, x2, etc)."}

                # Everything is valid, return with the validated data
                validated.update({
                    'system': system_text,
                    'x0': x0_str,
                    'tolerance': '1e-6',  # Default tolerance
                    'max_iter': '100'     # Default max iterations
                })
            except Exception as e:
                import traceback
                traceback.print_exc()
                return {'valid': False, 'message': f"Error validating system inputs: {str(e)}"}

        elif method in ["Jacobi Method", "Gauss-Seidel Method"]:
            try:
                # Parse matrix A
                import ast
                import numpy as np

                # Get the matrix A from the Text widget
                A_str = inputs['A']
                try:
                    A = ast.literal_eval(A_str)
                    A = np.array(A, dtype=float)

                    # Check if A is a square matrix
                    if A.ndim != 2 or A.shape[0] != A.shape[1]:
                        return {'valid': False, 'message': "Matrix A must be square."}

                    # For iterative methods, check diagonal dominance
                    if method in ["Jacobi Method", "Gauss-Seidel Method"]:
                        # Check if diagonally dominant
                        n = A.shape[0]
                        for i in range(n):
                            if abs(A[i,i]) <= sum(abs(A[i,j]) for j in range(n) if j != i):
                                return {'valid': False, 'message': "Matrix A should be diagonally dominant for convergence."}
                except Exception as e:
                    return {'valid': False, 'message': f"Invalid matrix format: {str(e)}"}

                # Parse vector b
                b_str = inputs['b']
                try:
                    b = ast.literal_eval(b_str)
                    b = np.array(b, dtype=float)

                    # Check if b has the right dimensions
                    if b.ndim != 1 or b.shape[0] != A.shape[0]:
                        return {'valid': False, 'message': f"Vector b must have {A.shape[0]} elements."}
                except Exception as e:
                    return {'valid': False, 'message': f"Invalid vector format: {str(e)}"}

                validated.update({'A': A.tolist(), 'b': b.tolist()})
            except Exception as e:
                return {'valid': False, 'message': f"Error validating matrix inputs: {str(e)}"}

        return validated

    except Exception as e:
        return {'valid': False, 'message': f"Validation error: {str(e)}"}