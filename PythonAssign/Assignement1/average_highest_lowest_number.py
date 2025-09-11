def average_highest_lowest_number(lst):
    
    """
    Compute the average of the highest and lowest number in a list.

    Parameters:
        numbers (list of float): A list of numbers.

    Returns:
        float: The average of the highest and lowest numbers in the list.

    Examples:
    >>> average_highest_lowest_number([1, 2, 3, 4, 5])
    3.0
    >>> average_highest_lowest_number([-10, 0, 10])
    0.0
    >>> average_highest_lowest_number([5, 3, 9, 2, 7])
    5.5
    """
    
    if lst is None:
        return None
    elif len(lst) > 0:
        maxValue = max(lst)
        minValue = min(lst)
        result = (maxValue + minValue)/2
        return result
    else:                                           
        return 0
print(average_highest_lowest_number([5, 2, 9, 1, 7])) 