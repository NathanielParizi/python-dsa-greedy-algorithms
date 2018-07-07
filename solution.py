def reachable(jumps):
    """Track the farthest reachable index in an array of nonnegative jump lengths."""
    farthest = 0
    for index, distance in enumerate(jumps):
        if index > farthest:
            return False
        farthest = max(farthest, index + distance)
    return True
