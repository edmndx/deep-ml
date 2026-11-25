def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if not a or any(len(row)!=len(b) for row in a):
        return -1
    
    return [sum(row_val*vec_val for row_val, vec_val in zip(row, b)) for row in a]