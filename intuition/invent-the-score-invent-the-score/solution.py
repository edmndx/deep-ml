import numpy as np

def similarity(search, doc):
    norm_product = np.linalg.norm(search) * np.linalg.norm(doc)
    if norm_product == 0:
            return 0.0
    return float(np.dot(search, doc) / norm_product)
