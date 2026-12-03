def clamp(value: int, low: int, high: int) -> int:
    """Value limited to the closed range [low, high]."""
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
