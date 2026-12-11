def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """    

    values = (a, b, c, h)
    a, b, c, h = (float(value) for value in values)
    
    def expression(a_val, b_val, c_val):
        result = a_val * b_val + c_val
        return float(result)

    d = expression(a, b, c)
    d_a = (expression(a + h, b, c) - d) / h
    d_b = (expression(a, b + h, c) - d) / h
    d_c = (expression(a, b, c + h) - d) / h

    return (d, float(d_a), float(d_b), float(d_c))
    
