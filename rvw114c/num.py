def clamp(value, low, high):
    return max(low, min(value, high))


def lerp(a, b, t):
    return a + (b - a) * t
