def areaOfCicle(r):
    """
    Compute the area of a circle given its radius.

    Parameters:
        radius (float): The radius of the circle.

    Returns:
        float: The area of the circle.

    Examples:
    >>> areaOfCicle(0)
    0.0
    >>> areaOfCicle(1)
    3.14
    >>> areaOfCicle(5)
    78.5
    """
    areaOfCicleResult = 3.14*(r**2)
    if areaOfCicleResult is None:
        return None
    else:
        return areaOfCicleResult
print(areaOfCicle(20))