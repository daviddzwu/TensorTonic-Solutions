import numpy as np

def gradient_check_product_chain(
    a: float,
    b: float,
    c: float,
    f: float,
    h: float,
) -> tuple[float, list, list, float]:
    """
    Returns loss, analytic gradients, numerical gradients, and maximum error.
    """
    e = a * b + c
    loss = e * f

    # analytical
    d_aAna = f * b
    d_bAna = f * a
    d_cAna = f
    d_fAna = e
    d_ana = [d_aAna, d_bAna, d_cAna, d_fAna]

    # numerical
    def expression(a_val, b_val, c_val, f_val):
        return float((a_val * b_val + c_val) * f_val)

    d_aNum = (expression(a + h, b, c, f) - loss) / h
    d_bNum = (expression(a, b + h, c, f) - loss) / h
    d_cNum = (expression(a, b, c + h, f) - loss) / h
    d_fNum = (expression(a, b, c, f + h) - loss) / h

    d_num = [d_aNum, d_bNum, d_cNum, d_fNum]

    max_diff = max(np.abs(np.asarray(d_ana) - np.asarray(d_num)))

    return (loss, [float(value) for value in d_ana], [float(value) for value in d_num], max_diff)

    
