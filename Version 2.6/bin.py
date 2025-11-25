def bin(x):
    """Convert an integer number to a binary string prefixed with "0b"."""
    if not isinstance(x, int):
        raise TypeError("bin() argument must be an integer")
    if x < 0:
        return '-0b' + bin(-x)[2:]
    bits = []
    if x == 0:
        bits.append('0')
    while x > 0:
        bits.append(str(x % 2))
        x //= 2
    bits.reverse()
    return '0b' + ''.join(bits)

print(bin(10))  # Output: 0b1010
print(bin(-10)) # Output: -0b1010