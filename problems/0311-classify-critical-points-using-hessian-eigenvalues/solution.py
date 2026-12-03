import numpy as np

def classify_critical_point(hessian: np.ndarray, tol: float = 1e-10):
    lambdas = np.linalg.eigvals(hessian)
    if (lambdas > tol).all():
        return -1
    if (lambdas < tol).all():
        return 1
    if (np.abs(lambdas) > tol).all():
        return 0
    else:
        return None