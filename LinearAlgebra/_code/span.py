import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

def create_span_animation(v1, v2, filename='span.gif', title="Linear Span"):
    """
    Creates an animation showing the span of two vectors.
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.grid(True, linestyle='--', alpha=0.3)
    ax.axhline(0, color='black', lw=1)
    ax.axvline(0, color='black', lw=1)
    
    # Base vectors
    ax.quiver(0, 0, v1[0], v1[1], color='blue', angles='xy', scale_units='xy', scale=1, label='v1', zorder=5)
    ax.quiver(0, 0, v2[0], v2[1], color='red', angles='xy', scale_units='xy', scale=1, label='v2', zorder=5)
    
    scatter = ax.scatter([], [], alpha=0.3, c='purple', s=10)
    points_x, points_y = [], []
    
    def update(frame):
        # Generate random linear combination
        a, b = np.random.uniform(-4, 4), np.random.uniform(-4, 4)
        new_point = a * v1 + b * v2
        points_x.append(new_point[0])
        points_y.append(new_point[1])
        scatter.set_offsets(np.c_[points_x, points_y])
        return scatter,

    plt.title(title)
    anim = FuncAnimation(fig, update, frames=60, interval=50, blit=True)
    anim.save(filename, writer='pillow')
    plt.close(fig)
    print(f"Generated {filename}")
