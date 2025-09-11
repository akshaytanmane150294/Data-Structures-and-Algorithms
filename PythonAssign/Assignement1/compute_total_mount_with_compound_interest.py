def compute_total_mount_with_compound_interest(p,r,n):
    """
    Calculate the total amount due for a loan after borrowing amount `p` for `n` months
    with an interest rate of `r`.

    Parameters:
        p (float): The starting principal amount.
        r (float): The interest rate (in percentage).
        n (int): The duration of the loan in months.

    Returns:
        float: The total amount due after `n` months.

    Example:
    >>> compute_total_mount_with_compound_interest(10000, 5, 36)
    11576.25
    >>> compute_total_mount_with_compound_interest(1000, 7, 24)
    1144.9
    >>> compute_total_mount_with_compound_interest(100, 3, 24)
    106.09
    """
    interestRate = r/100
    numberofmonths = n/12
    totalAmount = float(p*(1+interestRate)**numberofmonths)
    if totalAmount > 0:
        return float("{:.2f}".format(totalAmount))
    else:
        print("There is no compute total mount with Compound Interest")
print(compute_total_mount_with_compound_interest(10000,5,36))
