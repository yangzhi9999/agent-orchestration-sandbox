def admit(used: int, requested: int, limit: int) -> bool:
    return used + requested <= limit