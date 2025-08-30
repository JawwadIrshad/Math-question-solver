#SP24-BSSE-0038(JAWWAD IRSHAD)
#SP24-BSSE-0020(HAYYAN RAZA)
#SP24-BSSE-0001(ISMAIL)
#SP24-BSSE-0002(ASIM)

import sympy as sp

def math_operations():
    x, y, z = sp.symbols('x y z')

    while True:
        print("\n" + "="*60)
        print("Choose a topic:")
        print("1. Techniques of Differentiation")
        print("2. Extreme values of a function")
        print("3. Partial Derivatives")
        print("4. Taylor and Maclaurin Series")
        print("5. Indeterminate forms and L'Hopital's Rule")
        print("6. Integration")
        print("7. Vector Operations")
        print("8. Rectangular Coordinates in 3-Space")
        print("9. Area and Volume Topics")
        print("10. Exit")
        print("="*60)

        choice = input("\nEnter your choice (1/2/3/4/5/6/7/8/9/10): ").replace(" ", "")

        if choice == '10':
            print("\nExiting the program. Goodbye!")
            break

        elif choice == '1':
            print("\nTechniques of Differentiation: Choose an operation:")
            print("1. Chain Rule")
            print("2. Implicit Differentiation")
            sub_choice = input("\nEnter your choice (1/2): ").replace(" ", "")

            if sub_choice == '1':
                expr_input = input("Enter the function to differentiate (e.g., sin(x**2)): ").replace(" ", "")
                expr = sp.sympify(expr_input)
                derivative = sp.diff(expr, x)
                simplified_derivative = sp.trigsimp(derivative)  # Use trigsimp for better trigonometric simplification
                print("\nDerivative using Chain Rule:\n\n", sp.pretty(derivative), "\n")
                print("Simplified Derivative:\n\n", sp.pretty(simplified_derivative), "\n")

            elif sub_choice == '2':
                expr_input = input("Enter the implicit equation (e.g., x**2 + y**2 - 1): ").replace(" ", "")
                expr = sp.sympify(expr_input)
                derivative = sp.diff(expr, x)
                dy_dx = -derivative / sp.diff(expr, y)
                print("\nImplicit Derivative (dy/dx):\n\n", sp.pretty(dy_dx), "\n")
            else:
                print("\nInvalid choice.")

        elif choice == '2':
            print("\nExtreme Values: Choose a method:")
            print("1. First and Second Derivative Test")
            print("2. Extreme values of a function of two variables")
            sub_choice = input("\nEnter your choice (1/2): ").replace(" ", "")

            if sub_choice == '1':
                expr_input = input("Enter the function to analyze (e.g., x**3 - 3*x**2 + 2): ").replace(" ", "")
                expr = sp.sympify(expr_input)
                first_derivative = sp.diff(expr, x)
                critical_points = sp.solve(first_derivative, x)
                second_derivative = sp.diff(first_derivative, x)
                print("\nCritical Points:\n", critical_points)
                for point in critical_points:
                    test = second_derivative.subs(x, point)
                    if test > 0:
                        print(f"\nPoint {point} is a local minimum.")
                    elif test < 0:
                        print(f"\nPoint {point} is a local maximum.")
                    else:
                        print(f"\nPoint {point} is inconclusive.")

            elif sub_choice == '2':
                expr_input = input("Enter the function (e.g., x**2 + y**2): ").replace(" ", "")
                expr = sp.sympify(expr_input)
                partial_x = sp.diff(expr, x)
                partial_y = sp.diff(expr, y)
                critical_points = sp.solve([partial_x, partial_y], (x, y))
                print("\nCritical Points:\n", critical_points)

                # Hessian Determinant
                f_xx = sp.diff(partial_x, x)
                f_yy = sp.diff(partial_y, y)
                f_xy = sp.diff(partial_x, y)
                for point in critical_points:
                    hessian = f_xx.subs({x: point[0], y: point[1]}) * f_yy.subs({x: point[0], y: point[1]}) - (f_xy.subs({x: point[0], y: point[1]}))**2
                    if hessian > 0:
                        if f_xx.subs({x: point[0], y: point[1]}) > 0:
                            print(f"Point {point} is a local minimum.")
                        else:
                            print(f"Point {point} is a local maximum.")
                    elif hessian < 0:
                        print(f"Point {point} is a saddle point.")
                    else:
                        print(f"Point {point} is inconclusive.")

            else:
                print("\nInvalid choice.")

        elif choice == '3':
            print("\nPartial Derivatives: Choose an operation:")
            print("1. Compute Partial Derivatives")
            print("2. Integrating Rational Functions by Partial Fractions")
            sub_choice = input("\nEnter your choice (1/2): ").replace(" ", "")

            if sub_choice == '1':
                expr_input = input("Enter the multivariable function (e.g., x**2 + y**2 + z**2): ").replace(" ", "")
                expr = sp.sympify(expr_input)
                partial_x = sp.diff(expr, x)
                partial_y = sp.diff(expr, y)
                partial_z = sp.diff(expr, z)
                print("\nPartial Derivatives:\n")
                print("          ∂f/∂x:\n\n", sp.pretty(partial_x), "\n")
                print("          ∂f/∂y:\n\n", sp.pretty(partial_y), "\n")
                print("          ∂f/∂z:\n\n", sp.pretty(partial_z), "\n")

            elif sub_choice == '2':
                print("\nIntegrating Rational Functions by Partial Fractions:")
                expr_input = input("Enter the rational function (e.g., (x + 1) / (x**2 + x)): ").replace(" ", "")
                expr = sp.sympify(expr_input)

                # Step 1: Factorize the denominator
                print("\nFactored Denominator:")
                factored = sp.factor(sp.denom(expr))
                print(sp.pretty(factored), "\n")

                # Step 2: Decompose into partial fractions
                decomposed = sp.apart(expr)
                print("Partial Fraction Decomposition:")
                print(sp.pretty(decomposed), "\n")

                # Step 3: Integrate each term separately
                integral = sp.integrate(decomposed, x)
                print("Integral of the Rational Function:")
                print(sp.pretty(integral), " + C\n")

            else:
                print("\nInvalid choice.")

        elif choice == '4':
            print("\nTaylor and Maclaurin Series:\n")
            print("The Taylor/Maclaurin Series for a function (f(x)) around a point (a) is:")
            print(""" f(x) = f(a) + f'(a)(x-a) + f''(a)(x-a)^2 / 2! + f'''(a)(x-a)^3 / 3! + ...
                For the Maclaurin Series (a = 0), it simplifies to:
                f(x) = f(0) + f'(0)x + f''(0)x^2 / 2! + f'''(0)x^3 / 3! + ...
            """)
            expr_input = input("Enter the function (e.g., sin(x)): ").replace(" ", "")
            expr = sp.sympify(expr_input)
            a = input("Enter the center point (a) or 0 for Maclaurin: ").replace(" ", "")
            a = sp.sympify(a)
            order = int(input("Enter the order of the series: ").replace(" ", ""))
            taylor_series = sp.series(expr, x, a, order)
            print("\nTaylor/Maclaurin Series:\n\n", sp.pretty(taylor_series), "\n")

        elif choice == '5':
            expr_input = input("Enter the indeterminate form (e.g., sin(x)/x): ").replace(" ", "")
            expr = sp.sympify(expr_input)
            limit_point = input("Enter the point to compute the limit (e.g., 0): ").replace(" ", "")
            limit = sp.limit(expr, x, limit_point)
            print("\nLimit using L'Hopital's Rule:\n\n", sp.pretty(limit), "\n")

        elif choice == '6':
            print("\nIntegration: Choose a method:")
            print("1. Indefinite Integration")
            print("2. Definite Integration")
            sub_choice = input("\nEnter your choice (1/2): ").replace(" ", "")

            expr_input = input("Enter the function to integrate: ").replace(" ", "")
            expr = sp.sympify(expr_input)

            if sub_choice == '1':
                integral = sp.integrate(expr, x)
                print("\nIndefinite Integration:\n\n", sp.pretty(integral), " + C \n")

            elif sub_choice == '2':
                lower_limit = float(input("Enter the lower limit: ").replace(" ", ""))
                upper_limit = float(input("Enter the upper limit: ").replace(" ", ""))
                definite_integral = sp.integrate(expr, (x, lower_limit, upper_limit))
                print("\nDefinite Integration:\n\n", sp.pretty(definite_integral), "\n")
            else:
                print("\nInvalid choice.")

        elif choice == '7':
            print("\nVector Operations: Choose an operation:")
            print("1. Direction Angles, Cosines, and Ratios")
            print("2. Parametric Equation of a Line")
            print("3. Equation of a Plane")
            print("4. Equation of a Sphere")
            print("5. Dot Product and Cross Product")
            print("6. Magnitude of a Vector")
            sub_choice = input("\nEnter your choice (1/2/3/4/5/6): ").replace(" ", "")

            if sub_choice == '1':
                vector = sp.Matrix([float(input("Enter x component: ").replace(" ", "")), float(input("Enter y component: ").replace(" ", "")), float(input("Enter z component: ").replace(" ", ""))])
                magnitude = sp.sqrt(sum(i**2 for i in vector))
                direction_cosines = [i/magnitude for i in vector]
                print("\nDirection Ratios:\n\n", vector, "\n")
                print("Direction Cosines:\n\n", direction_cosines, "\n")

                # Compute direction angles (in degrees)
                direction_angles = [sp.acos(cosine) * 180 / sp.pi for cosine in direction_cosines]
                print("Direction Angles (degrees):\n\n", direction_angles, "\n")

            elif sub_choice == '2':
                point = sp.Matrix([float(input("Enter x0: ").replace(" ", "")), float(input("Enter y0: ").replace(" ", "")), float(input("Enter z0: ").replace(" ", ""))])
                direction = sp.Matrix([float(input("Enter dx: ").replace(" ", "")), float(input("Enter dy: ").replace(" ", "")), float(input("Enter dz: ").replace(" ", ""))])
                param_eq = point + sp.symbols('t') * direction
                print("\nParametric Equation of the Line:\n\n", param_eq, "\n")

            elif sub_choice == '3':
                point = sp.Matrix([float(input("Enter x0: ").replace(" ", "")), float(input("Enter y0: ").replace(" ", "")), float(input("Enter z0: ").replace(" ", ""))])
                normal = sp.Matrix([float(input("Enter dx: ").replace(" ", "")), float(input("Enter dy: ").replace(" ", "")), float(input("Enter dz: ").replace(" ", ""))])
                equation = normal.dot(sp.Matrix([x, y, z]) - point)
                print("\nEquation of the Plane:\n\n", equation, "\n")

            elif sub_choice == '4':
                center = sp.Matrix([float(input("Enter x0: ").replace(" ", "")), float(input("Enter y0: ").replace(" ", "")), float(input("Enter z0: ").replace(" ", ""))])
                radius = float(input("Enter the radius: ").replace(" ", ""))
                equation = (x - center[0])**2 + (y - center[1])**2 + (z - center[2])**2 - radius**2
                print("\nEquation of the Sphere:\n\n", sp.pretty(equation), "\n")

            elif sub_choice == '5':
                vector1 = sp.Matrix([float(input("Enter x1: ").replace(" ", "")), float(input("Enter y1: ").replace(" ", "")), float(input("Enter z1: ").replace(" ", ""))])
                vector2 = sp.Matrix([float(input("Enter x2: ").replace(" ", "")), float(input("Enter y2: ").replace(" ", "")), float(input("Enter z2: ").replace(" ", ""))])
                dot_product = vector1.dot(vector2)
                cross_product = vector1.cross(vector2)
                print("\nDot Product:\n\n", dot_product, "\n")
                print("Cross Product:\n\n", cross_product, "\n")

            elif sub_choice == '6':
                vector = sp.Matrix([float(input("Enter x component: ").replace(" ", "")), float(input("Enter y component: ").replace(" ", "")), float(input("Enter z component: ").replace(" ", ""))])
                magnitude = sp.sqrt(sum(i**2 for i in vector))
                print("\nMagnitude of the Vector:\n\n", magnitude, "\n")

            else:
                print("\nInvalid choice.")

        elif choice == '8':
            print("\nRectangular Coordinates in 3-Space: Choose an operation:")
            print("1. Distance Between Two Points")
            print("2. Midpoint of a Line Segment")
            sub_choice = input("\nEnter your choice (1/2): ").replace(" ", "")

            if sub_choice == '1':
                point1 = sp.Matrix([float(input("Enter x1: ").replace(" ", "")), \
                                    float(input("Enter y1: ").replace(" ", "")), \
                                    float(input("Enter z1: ").replace(" ", ""))])
                point2 = sp.Matrix([float(input("Enter x2: ").replace(" ", "")), \
                                    float(input("Enter y2: ").replace(" ", "")), \
                                    float(input("Enter z2: ").replace(" ", ""))])

                distance = sp.sqrt(sum((point1[i] - point2[i])**2 for i in range(3)))
                print("\nDistance Between Points:\n\n", distance, "\n")

            elif sub_choice == '2':
                point1 = sp.Matrix([float(input("Enter x1: ").replace(" ", "")), \
                                    float(input("Enter y1: ").replace(" ", "")), \
                                    float(input("Enter z1: ").replace(" ", ""))])
                point2 = sp.Matrix([float(input("Enter x2: ").replace(" ", "")), \
                                    float(input("Enter y2: ").replace(" ", "")), \
                                    float(input("Enter z2: ").replace(" ", ""))])

                midpoint = [(point1[i] + point2[i]) / 2 for i in range(3)]
                print("\nMidpoint of the Line Segment:\n\n", midpoint, "\n")

            else:
                print("\nInvalid choice.")


        elif choice == '9':
            print("\nArea and Volume Topics: Choose an operation:")
            print("1. Area Between Two Curves")
            print("2. Volumes by Slicing (Disks and Washers)")
            print("3. Volumes by Cylindrical Shells")
            print("4. Length of a Plane Curve")
            print("5. Area of a Surface of Revolution")
            sub_choice = input("\nEnter your choice (1/2/3/4/5): ").replace(" ", "")

            if sub_choice == '1':
                print("\nArea Between Two Curves:")
                expr1 = sp.sympify(input("Enter the upper function f(x): ").replace(" ", ""))
                expr2 = sp.sympify(input("Enter the lower function g(x): ").replace(" ", ""))
                a = float(input("Enter the lower limit a: ").replace(" ", ""))
                b = float(input("Enter the upper limit b: ").replace(" ", ""))
                area = sp.integrate(expr1 - expr2, (x, a, b))
                print("\nArea Between Two Curves:\n\n", sp.pretty(area), "\n")

            elif sub_choice == '2':
                print("\nVolumes by Slicing (Disks and Washers):")
                outer = sp.sympify(input("Enter the outer radius function R(x): ").replace(" ", ""))
                inner = sp.sympify(input("Enter the inner radius function r(x) (or 0 if not applicable): ").replace(" ", ""))
                a = float(input("Enter the lower limit a: ").replace(" ", ""))
                b = float(input("Enter the upper limit b: ").replace(" ", ""))
                volume = sp.pi * sp.integrate(outer**2 - inner**2, (x, a, b))
                print("\nVolume by Slicing:\n\n", sp.pretty(volume), "\n")

            elif sub_choice == '3':
                print("\nVolumes by Cylindrical Shells:")
                height = sp.sympify(input("Enter the height function h(x): ").replace(" ", ""))
                a = float(input("Enter the lower limit a: ").replace(" ", ""))
                b = float(input("Enter the upper limit b: ").replace(" ", ""))
                volume = 2 * sp.pi * sp.integrate(x * height, (x, a, b))
                print("\nVolume by Cylindrical Shells:\n\n", sp.pretty(volume), "\n")

            elif sub_choice == '4':
                print("\nLength of a Plane Curve:")
                curve = sp.sympify(input("Enter the function f(x): ").replace(" ", ""))
                a = float(input("Enter the lower limit a: ").replace(" ", ""))
                b = float(input("Enter the upper limit b: ").replace(" ", ""))
                length = sp.integrate(sp.sqrt(1 + sp.diff(curve, x)**2), (x, a, b))
                print("\nLength of the Curve:\n\n", sp.pretty(length), "\n")

            elif sub_choice == '5':
                print("\nArea of a Surface of Revolution:")
                curve = sp.sympify(input("Enter the function f(x): ").replace(" ", ""))
                axis = input("Enter the axis of rotation (x or y): ").lower()
                a = float(input("Enter the lower limit a: ").replace(" ", ""))
                b = float(input("Enter the upper limit b: ").replace(" ", ""))
                if axis == 'x':
                    surface_area = 2 * sp.pi * sp.integrate(curve * sp.sqrt(1 + sp.diff(curve, x)**2), (x, a, b))
                elif axis == 'y':
                    surface_area = 2 * sp.pi * sp.integrate(x * sp.sqrt(1 + (1 / sp.diff(curve, x))**2), (x, a, b))
                else:
                    print("Invalid axis.")
                    continue
                print("\nArea of the Surface of Revolution:\n\n", sp.pretty(surface_area), "\n")    

        else:
            print("\nInvalid choice. Please select a valid option.")

if __name__ == "__main__":
    math_operations()