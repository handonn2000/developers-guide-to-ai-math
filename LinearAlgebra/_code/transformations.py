"""
Matrix transformation visualizations.
Includes grid transformations, scatter transformations, and matrix multiplication animations.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from IPython.display import Image


def create_grid_gif(M, filename="grid_transformation.gif"):
    """
    Creates an animation showing how a matrix M transforms a grid.
    Shows the grid warping smoothly from identity to the transformation.
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    
    def update(frame):
        ax.clear()
        alpha = frame / 20.0
        T = np.eye(2) * (1 - alpha) + M * alpha
        
        # Draw grid
        for i in range(-5, 6):
            # Vertical lines
            p1 = T @ np.array([i, -5])
            p2 = T @ np.array([i, 5])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='gray', alpha=0.5)
            # Horizontal lines
            p1 = T @ np.array([-5, i])
            p2 = T @ np.array([5, i])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='gray', alpha=0.5)
            
        ax.set_xlim(-10, 10)
        ax.set_ylim(-10, 10)
        ax.set_aspect('equal')
        
    ani = animation.FuncAnimation(fig, update, frames=21, interval=50)
    ani.save(filename, writer='pillow')
    plt.close()
    print(f"Generated {filename}")
    return Image(filename)


def create_scatter_gif(M, filename="scatter_transformation.gif"):
    """
    Creates an animation showing individual points being transformed by matrix M.
    Shows how discrete points move under the transformation.
    """
    import matplotlib
    matplotlib.use('Agg')
    
    fig, ax = plt.subplots(figsize=(6, 6))
    
    # Generate random points
    np.random.seed(42)
    n_points = 50
    original_points = np.random.uniform(-5, 5, (2, n_points))
    
    def update(frame):
        ax.clear()
        alpha = frame / 20.0
        T = np.eye(2) * (1 - alpha) + M * alpha
        
        # Transform points
        transformed = T @ original_points
        
        # Plot original (ghosted) and transformed points
        ax.scatter(original_points[0], original_points[1], c='gray', alpha=0.3, s=30)
        ax.scatter(transformed[0], transformed[1], c='blue', alpha=0.8, s=30)
        
        # Draw basis vectors
        i_hat_new = T @ np.array([1, 0])
        j_hat_new = T @ np.array([0, 1])
        ax.arrow(0, 0, i_hat_new[0], i_hat_new[1], color='green', width=0.05, head_width=0.3, alpha=0.7)
        ax.arrow(0, 0, j_hat_new[0], j_hat_new[1], color='orange', width=0.05, head_width=0.3, alpha=0.7)
        
        ax.set_xlim(-10, 10)
        ax.set_ylim(-10, 10)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.axhline(0, color='black', lw=0.5)
        ax.axvline(0, color='black', lw=0.5)
        ax.set_title(f"Point Transformation (α={alpha:.2f})")
        
    ani = animation.FuncAnimation(fig, update, frames=21, interval=100)
    ani.save(filename, writer='pillow')
    plt.close()
    print(f"Generated {filename}")


def create_matrix_multiplication_gif(A, B, filename="matrix_mult.gif"):
    """
    Creates a 2-step animation showing matrix multiplication (B rotation, then A shear).
    Shows the transformation clearly in two distinct phases with explanatory notes.
    """
    import matplotlib
    matplotlib.use('Agg')
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Generate grid for visualization
    x = np.linspace(-4, 4, 9)
    y = np.linspace(-4, 4, 9)
    grid_x, grid_y = [], []
    for xi in x:
        for yi in y:
            grid_x.append(xi)
            grid_y.append(yi)
    grid_points = np.array([grid_x, grid_y])
    
    # Total frames: 15 for rotation + 5 pause + 15 for shear + 5 pause = 40
    total_frames = 40
    
    def update(frame):
        ax.clear()
        
        # Phase 1: Apply rotation B (frames 0-14)
        if frame < 15:
            alpha = frame / 15.0
            T = np.eye(2) * (1 - alpha) + B * alpha
            phase_text = "STEP 1: Rotation (90°)"
            color = '#FF6B6B'
        # Pause (frames 15-19)
        elif frame < 20:
            T = B
            phase_text = "STEP 1: Rotation Complete"
            color = '#FF6B6B'
        # Phase 2: Apply shear A (frames 20-34)
        elif frame < 35:
            alpha = (frame - 20) / 15.0
            T = (np.eye(2) * (1 - alpha) + A * alpha) @ B
            phase_text = "STEP 2: Shear"
            color = '#4ECDC4'
        # Final pause (frames 35-39)
        else:
            T = A @ B
            phase_text = "FINAL: A × B Complete"
            color = '#95E1D3'
        
        # Transform grid points
        transformed = T @ grid_points
        
        # Draw grid lines
        for i in range(len(x)):
            # Vertical lines
            y_vals = np.array(y)
            line_points = np.array([[x[i]] * len(y), y_vals])
            transformed_line = T @ line_points
            ax.plot(transformed_line[0], transformed_line[1], 'gray', alpha=0.4, lw=0.8)
        for i in range(len(y)):
            # Horizontal lines  
            x_vals = np.array(x)
            line_points = np.array([x_vals, [y[i]] * len(x)])
            transformed_line = T @ line_points
            ax.plot(transformed_line[0], transformed_line[1], 'gray', alpha=0.4, lw=0.8)
        
        # Plot transformed points
        ax.scatter(transformed[0], transformed[1], c=color, alpha=0.6, s=40, edgecolors='white', linewidth=0.5)
        
        # Draw basis vectors with labels
        i_hat = T @ np.array([1, 0])
        j_hat = T @ np.array([0, 1])
        ax.arrow(0, 0, i_hat[0], i_hat[1], color='#2ECC71', width=0.08, head_width=0.4, 
                length_includes_head=True, label='î (i-hat)', zorder=10)
        ax.arrow(0, 0, j_hat[0], j_hat[1], color='#E74C3C', width=0.08, head_width=0.4,
                length_includes_head=True, label='ĵ (j-hat)', zorder=10)
        
        # Styling - Black background theme
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.1, linestyle='--', color='white')
        ax.axhline(0, color='white', lw=1.5, alpha=0.3)
        ax.axvline(0, color='white', lw=1.5, alpha=0.3)
        ax.set_facecolor('black')
        fig.patch.set_facecolor('black')
        
        # Add explanatory notes for each phase
        note_y = -5.5
        if frame < 20:
            # Step 1 notes
            note = f"Applying B = [[{B[0,0]:.0f}, {B[0,1]:.0f}], [{B[1,0]:.0f}, {B[1,1]:.0f}]]\nRotates space 90° counterclockwise"
            ax.text(0, note_y, note, ha='center', va='top', fontsize=10, color='white',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='#8B0000', edgecolor='#FF6B6B', alpha=0.8))
        elif frame < 35:
            # Step 2 notes
            note = f"Applying A = [[{A[0,0]:.0f}, {A[0,1]:.0f}], [{A[1,0]:.0f}, {A[1,1]:.0f}]]\nShears the rotated space horizontally"
            ax.text(0, note_y, note, ha='center', va='top', fontsize=10, color='white',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='#006B5E', edgecolor='#4ECDC4', alpha=0.8))
        else:
            # Final result
            result = A @ B
            note = f"Result: A × B = [[{result[0,0]:.0f}, {result[0,1]:.0f}], [{result[1,0]:.0f}, {result[1,1]:.0f}]]\n\"Apply B first, then A\""
            ax.text(0, note_y, note, ha='center', va='top', fontsize=10, color='white',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='#2C5F2D', edgecolor='#95E1D3', alpha=0.8))
        
        # Title with current transformation
        ax.set_title(f'{phase_text}\nCurrent Transform: [{T[0,0]:.2f}, {T[0,1]:.2f}; {T[1,0]:.2f}, {T[1,1]:.2f}]',
                    fontsize=14, fontweight='bold', pad=15, color='white')
        legend = ax.legend(loc='upper right', fontsize=10)
        legend.get_frame().set_facecolor('black')
        legend.get_frame().set_edgecolor('white')
        legend.get_frame().set_alpha(0.8)
        for text in legend.get_texts():
            text.set_color('white')
        
    ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=100)
    ani.save(filename, writer='pillow')
    plt.close()
    print(f"Generated {filename}")
