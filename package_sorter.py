"""
Package sorting module for dispatching packages to appropriate stacks.
"""


def sort(width, height, length, mass):
    """
    Sort packages into stacks based on their dimensions and mass.

    Args:
        width (float): Package width in centimeters
        height (float): Package height in centimeters
        length (float): Package length in centimeters
        mass (float): Package mass in kilograms

    Returns:
        str: Stack name - "STANDARD", "SPECIAL", or "REJECTED"

    Rules:
        - Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - Heavy: mass >= 20 kg
        - STANDARD: not bulky and not heavy
        - SPECIAL: bulky or heavy (but not both)
        - REJECTED: both bulky and heavy
    """
    # Calculate volume
    volume = width * height * length

    # Determine if package is bulky
    is_bulky = False
    if volume >= 1_000_000:
        is_bulky = True
    if width >= 150 or height >= 150 or length >= 150:
        is_bulky = True

    # Determine if package is heavy
    is_heavy = False
    if mass >= 20:
        is_heavy = True

    # Dispatch to appropriate stack
    if is_bulky and is_heavy:
        return "REJECTED"

    if is_bulky or is_heavy:
        return "SPECIAL"

    return "STANDARD"
