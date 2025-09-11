import math
def compute_quadratic_roots(a, b, c):
    """
        Compute the roots of a quadratic equation.
        Parameters:
            a (float): Coefficient of x^2.
            b (float): Coefficient of x.
            c (float): Constant term.

        Returns:
            tuple: A tuple containing the roots of the quadratic equation.
                If the roots are real, returns (root1, root2).
                If the roots are complex, returns (real_part ± imaginary_part).
        Example:
        >>> compute_quadratic_roots(1, 5, 6)
        (-3.0, -2.0)
        >>> compute_quadratic_roots(1, -3, 2)
        (1.0, 2.0)
    """
    square = pow(b, 2)
    result1 = square - 4 * a * c
    if result1 > 0:
        root1 = (-b - math.sqrt(result1)) / 2 * a
        root2 = (-b + math.sqrt(result1)) / 2 * a
        return root1, root2
    elif result1 == 0:
        root3 = -b / (2 * a)
        return root3
    else:
        return "There are no roots"

print(compute_quadratic_roots(1, 5, 6))
