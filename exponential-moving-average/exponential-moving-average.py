def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    # Write code here
    ema = []
    for t in range(len(values)):
        total = (1 - alpha) ** t * values[0]
        for i in range(1, t + 1):
            total += alpha * (1 -alpha) ** (t -i) * values[i] 
        ema.append(total) 

    return ema