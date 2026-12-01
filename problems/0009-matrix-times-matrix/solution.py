def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or any(len(row)!=len(b) for row in a):
        return -1
    
    return [[sum(row_val * col_val for row_val, col_val in zip(row, col)) for col in zip(*b)] for row in a]