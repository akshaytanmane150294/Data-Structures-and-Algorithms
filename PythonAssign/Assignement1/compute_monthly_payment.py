def compute_monthly_payment(amt,r,n):
    """
    Calculate the monthly payment for a loan amount `amt`, interest rate `r`, and loan duration in months `n`.

    Parameters:
        amt (float): The loan amount.
        r (float): The annual interest rate (in percentage).
        n (int): The loan duration in months.

    Returns:
        float: The monthly payment.

    Example:
    >>> compute_monthly_payment(12000, 5, 36)
    359.65076525598664

    >>> compute_monthly_payment(10000, 5, 36)
    299.7089710466555
    """
    p = amt * r/1200
    value = (1+r/1200)**n
    # Monthly_payment = p * ((1+r/1200)**n/(1+r/1200)**n -1)
    Monthly_payment = p * (value/(value-1))
    if Monthly_payment is None:
        return None
    else:
        return Monthly_payment
print(compute_monthly_payment(12000,5,36))