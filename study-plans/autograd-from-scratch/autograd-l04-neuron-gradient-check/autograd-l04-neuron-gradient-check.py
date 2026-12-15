import torch

def neuron_gradient_check(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, h: float) -> tuple:
    """
    Returns five tensors: analytic/numerical weight gradients, analytic/numerical bias gradients, maximum error.
    """
    h = float(h)
    x = inputs.to(dtype=torch.float64)
    w = weights.to(dtype=torch.float64)
    b = bias.to(dtype=torch.float64)

    y = torch.tanh(torch.sum(w * x) + b)
    d_local= 1 - torch.square(y)
    dw_ana = d_local * x
    dw_num = torch.empty_like(w)
    
    for i in range(w.numel()):
        perturbed_weights = w.clone()
        perturbed_weights[i] += h
        perturbed_output = torch.tanh(torch.sum(perturbed_weights * x) + b)
        dw_num[i] = (perturbed_output - y) / h
    db_ana = d_local
    db_num = (torch.tanh(torch.sum(x * w) + b + h) - y) / h
    b_error = torch.max(torch.abs(db_num - db_ana))
    if w.numel() == 0:
        max_error = b_error
    else:
        w_error = torch.max(torch.abs(dw_num - dw_ana))
        max_error = torch.maximum(w_error, b_error)

    return (dw_ana, dw_num, db_ana, db_num, max_error)
    
    
