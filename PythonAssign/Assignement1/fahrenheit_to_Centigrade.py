def fahrenheit_to_Centigrade(f):
    """
    Convert a given temperature in Fahrenheit to Centigrade.

    Parameters:
        F (float): Temperature in Fahrenheit.

    Returns:
        float: Temperature in Centigrade.

    Examples:
    >>> fahrenheit_to_Centigrade(32)
    0.0
    >>> fahrenheit_to_Centigrade(212)
    100.0
    >>> fahrenheit_to_Centigrade(98.6)
    37.0
    """
    centigrade = (f-32)*5/9
    if centigrade is None:
        return None
    else:
        '''This line is only for decimal second place'''
        return float("{:.2f}".format(centigrade))
print(fahrenheit_to_Centigrade(54))