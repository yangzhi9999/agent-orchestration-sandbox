def clamp_int(value: int, lo: int, hi: int) -> int:
  if type(value) is not int or type(lo) is not int or type(hi) is not int:
    raise TypeError
  if lo > hi:
    raise ValueError
  if value < lo:
    return lo
  if value > hi:
    return hi
  return value