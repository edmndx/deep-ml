def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    if len(a) != len(b):
        return -1
    return [a+b for a, b in zip(a, b, strict=True)]