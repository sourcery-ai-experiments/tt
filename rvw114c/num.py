def clamp(value, low, high):
    return max(low, min(value, high))


def lerp(a, b, t):
    return a + (b - a) * t


def sign(x):
    return (x > 0) - (x < 0)
