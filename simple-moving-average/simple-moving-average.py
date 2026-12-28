def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    # Write code here
    result = []
    for i in range(len(values) - window_size + 1):
        sum = 0 
        for j in range(window_size):
            sum += values[i+j] 
        result.append((1/window_size) * sum)
    return result