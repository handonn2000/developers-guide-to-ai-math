"""
Vector visualization utilities.
Static plots for displaying vectors in 2D space.
"""
import numpy as np
import matplotlib.pyplot as plt


def create_vector_plot(v1, v2, filename="vector_plot.png"):
    """
    Creates a static plot of two vectors.
    Perfect for showing vector addition, magnitude, and direction.
    
    Args:
        v1: First vector as numpy array [x, y]
        v2: Second vector as numpy array [x, y]
        filename: Output filename for the plot
    """
    import matplotlib
    matplotlib.use('Agg')
    
    fig, ax = plt.subplots(figsize=(6, 6))
    
    # Plot vectors
    ax.quiver(0, 0, v1[0], v1[1], color='blue', angles='xy', scale_units='xy', scale=1, 
              label=f'Vector A ({v1[0]}, {v1[1]})', width=0.006)
    ax.quiver(0, 0, v2[0], v2[1], color='red', angles='xy', scale_units='xy', scale=1,
              label=f'Vector B ({v2[0]}, {v2[1]})', width=0.006)
    
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.axhline(0, color='black', lw=1)
    ax.axvline(0, color='black', lw=1)
    ax.legend()
    ax.set_title("Vectors as Directions/State")
    ax.set_aspect('equal')
    
    plt.savefig(filename, dpi=100, bbox_inches='tight')
    plt.close()
    print(f"Generated {filename}")
