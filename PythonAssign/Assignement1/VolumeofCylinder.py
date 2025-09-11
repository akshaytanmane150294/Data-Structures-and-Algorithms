
def VolumeofCylinder(r,h):
    """
    Compute the volume of a cylinder given its length and diameter.

    Parameters:
        length (float): The length of the cylinder.
        diameter (float): The diameter of the cylinder.

    Returns:
        float: The volume of the cylinder.

    Examples:
    >>> VolumeofCylinder(10, 4)
    1256.0
    >>> VolumeofCylinder(5, 2)
    157.0
    >>> VolumeofCylinder(20, 8)
    10048.0
    """
    VolumeofCylinderResult = 3.14*(r**2*h)
    if VolumeofCylinderResult is None:
        return None
    else:
        return VolumeofCylinderResult
print(VolumeofCylinder(20,4))