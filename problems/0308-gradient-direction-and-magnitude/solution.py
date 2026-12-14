import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    
    if np.sqrt(sum(np.square(gradient))) == 0:
        return {
            'magnitude': 0.0,
            'direction': [0.0] * len(gradient),
            'descent_direction': [0.0] * len(gradient)
        }
    if np.linalg.norm(gradient)==0:
        direction = np.zeros_like(gradient)
    else:
        direction = gradient / np.sqrt(sum(np.square(gradient)))
    magnitude=np.sqrt(sum(np.square(gradient)))
    direction=(np.asarray(gradient, dtype=float))/(np.linalg.norm(np.asarray(gradient, dtype=float)))
    descent_direction= -direction
    
    return {
    'magnitude': magnitude,
    'direction': direction,
    'descent_direction': descent_direction,
    }
    