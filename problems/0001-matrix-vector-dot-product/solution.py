def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    ashape = []
    ashape.append(len(a) if a is not None else 0)
    ashape.append(len(a[0]) if a[0] is not None else 0)
    bshape = []
    bshape.append(len(b) if b is not None else 0)
    
    if ashape[1] != bshape[0]:
        return -1
    result = []
    temp = list()
    for ctr0 in range(bshape[0]):
        sum = 0
        for ctr1 in range(ashape[1]):
            sum += (a[ctr0][ctr1] * b[ctr1])
        temp.append(sum)
    return temp
    pass


    '''
    from operator import mul


def matrix_dot_vector(a: list[list[float]], b: list[float]) -> list[float] | int:
    """Compute the dot product of matrix `a` (n x m) and vector `b` (m).

    Returns a list of length n if dimensions are compatible, otherwise -1.
    """
    m = len(b)
    if not a or m == 0:
        return -1

    # Ensure every row in `a` has length `m` (rejects empty rows and ragged matrices).
    if any(len(row) != m for row in a):
        return -1

    # `sum(map(mul, row, b))` avoids generator allocation overhead per inner product
    # while keeping inner iteration in C-backed built-ins.
    return [sum(map(mul, row, b)) for row in a]
    # return [sum(x*y for x,y in zip(row, b)) for row in a]
    '''

