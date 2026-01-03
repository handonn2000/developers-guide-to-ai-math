import numpy as np
import os

# Import visualization modules
from gaussian import create_gaussian_elimination_gif, create_gaussian_elimination_3d_gif
from span import create_span_animation
from transformations import create_grid_gif, create_scatter_gif, create_matrix_multiplication_gif
from vectors import create_vector_plot

def generate_visualizations():
    print("Starting visualization generation...")
    
    # --- Gaussian Elimination Visualizations (2_UtilityBelt/static) ---
    utility_belt_static = '2_UtilityBelt/static'
    if not os.path.exists(utility_belt_static):
        os.makedirs(utility_belt_static)

    print("Generating 2D Gaussian Elimination animation...")
    A_2d = np.array([[2, 1], [1, 2]])
    b_2d = np.array([5, 4])
    create_gaussian_elimination_gif(
        A_2d, 
        b_2d, 
        filename=os.path.join(utility_belt_static, 'gaussian_2d.gif')
    )

    print("\nGenerating 3D Gaussian Elimination animation...")
    A_3d = np.array([[2, 1, 1], [1, 2, 1], [1, 1, 2]])
    b_3d = np.array([4, 4, 4])
    create_gaussian_elimination_3d_gif(
        A_3d, 
        b_3d, 
        filename=os.path.join(utility_belt_static, 'gaussian_3d.gif')
    )
    
    # --- Span Visualizations (0_Infrastructure/static) ---
    print("\nGenerating Span animations...")
    infra_static = '0_Infrastructure/static'
    if not os.path.exists(infra_static):
        os.makedirs(infra_static)
    
    create_span_animation(np.array([1, 0]), np.array([0, 1]), 
                          filename=os.path.join(infra_static, 'independent_span.gif'), 
                          title="Independent: Fills the Space")
    
    create_span_animation(np.array([1, 1]), np.array([2, 2]), 
                          filename=os.path.join(infra_static, 'dependent_span.gif'), 
                          title="Dependent: Collapses to a Line")

    # --- 0.1 Vectors and Matrices Visualizations (0_Infrastructure/static) ---
    print("\nGenerating 0.1 Vectors and Matrices visualizations...")
    
    # Vector plot
    v1 = np.array([3, 2])
    v2 = np.array([-1, 4])
    create_vector_plot(v1, v2, filename=os.path.join(infra_static, 'vector_plot.png'))
    
    # Matrix transformation animations
    M = np.array([[2, 0], [0, 0.5]])
    create_scatter_gif(M, filename=os.path.join(infra_static, 'scatter_transformation.gif'))
    create_grid_gif(M, filename=os.path.join(infra_static, 'grid_transformation.gif'))
    
    # Matrix multiplication animation
    B = np.array([[0, -1], [1, 0]])    # Rotate 90 deg
    A = np.array([[1, 2], [0, 1]])     # Shear
    create_matrix_multiplication_gif(A, B, filename=os.path.join(infra_static, 'matrix_mult.gif'))

    print("\nAll visualizations generated successfully.")

if __name__ == "__main__":
    generate_visualizations()
