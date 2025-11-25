def chraracter(integer):
    """Return the string representing a character whose Unicode code point is the integer."""
    if not isinstance(integer, int):
        raise TypeError("chr() argument must be an integer")
    if integer < 0 or integer > 0x10FFFF:
        raise ValueError("chr() arg not in range(0x110000)")
    return ''.join(map(chr, [integer]))



print(chraracter(65))  # Output: 'A'
print(chraracter(8364))  # Output: '€'