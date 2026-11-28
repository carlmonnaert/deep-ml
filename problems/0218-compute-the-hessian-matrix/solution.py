from typing import Callable
import numpy as np
def compute_hessian(f: Callable[[list[float]], float], point: list[float], h: float = 1e-5) -> list[list[float]]:
    """
    Compute the Hessian matrix of function f at the given point using finite differences.
    
    Args:
        f: A scalar function that takes a list of floats and returns a float
        point: The point at which to compute the Hessian (list of coordinates)
        h: Step size for finite differences (default: 1e-5)
        
    Returns:
        The Hessian matrix as a list of lists (n x n where n = len(point))
    """
    x = np.asarray(point)
    n = np.shape(x)[0]
    H = np.zeros((n,n))
    for i in range(n):
        dxi = np.zeros_like(x)
        dxi[i] += h
        for j in range(n):
            dxj = np.zeros_like(x)
            dxj[j] += h
            H[i,j] = (f(x+dxi+dxj) - f(x+dxj) - f(x+dxi) + f(x))/h**2
    return H