def Centigrade_to_Fahrenheit(c):
    """
    Convert a given temperature in Centigrade to Fahrenheit.

    Parameters:
        C (float): Temperature in Centigrade.

    Returns:
        float: Temperature in Fahrenheit.

    Examples:
    >>> Centigrade_to_Fahrenheit(0)
    32.0
    >>> Centigrade_to_Fahrenheit(100)
    212.0
    >>> Centigrade_to_Fahrenheit(37)
    98.6
    """
    Fahrenheit = (9*c)/5 +32
    if Fahrenheit is None:
        return None
    else:
        '''This line is only for decimal second place'''
        return float("{:.2f}".format(Fahrenheit))
print(Centigrade_to_Fahrenheit(20))