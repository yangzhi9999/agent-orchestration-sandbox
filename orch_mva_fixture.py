def admit(used: int, requested: int, limit: int) -> bool:
    if used < 0 or requested < 0 or limit < 0:
        raise ValueError
    return used + requested <= limit
