import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from mpl_toolkits.mplot3d import Axes3D
# from IPython.display import Image, display, HTML # Not needed for file generation only
import matplotlib

def create_gaussian_elimination_gif(A, b, filename='gaussian_2d.gif'):
    '''
    Creates a premium 2D animation of Gaussian Elimination with 3Blue1Brown aesthetic.
    '''
    matplotlib.use('Agg')
    
    plt.rcParams.update({
        'mathtext.fontset': 'cm',
        'font.family': 'serif',
        'text.color': 'white'
    })
    
    fig = plt.figure(figsize=(16, 8), facecolor='black')
    ax_graph = fig.add_subplot(1, 2, 1)
    ax_matrix = fig.add_subplot(1, 2, 2)
    
    def style_2d_ax(ax):
        ax.set_facecolor('black')
        ax.set_axis_off()
        lim = 8
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        
        # Subtle Grid
        grid_ticks = np.arange(-lim, lim + 1, 2)
        for g in grid_ticks:
            ax.axhline(g, color='white', lw=0.5, alpha=0.1)
            ax.axvline(g, color='white', lw=0.5, alpha=0.1)
            
        # Custom Axes with Arrows
        ax.annotate('', xy=(lim+0.5, 0), xytext=(-lim-0.5, 0), arrowprops=dict(arrowstyle='->', color='white', lw=1, alpha=0.6))
        ax.annotate('', xy=(0, lim+0.5), xytext=(0, -lim-0.5), arrowprops=dict(arrowstyle='->', color='white', lw=1, alpha=0.6))
        ax.text(lim+0.2, 0.2, 'X', color='white', fontsize=12, fontweight='bold')
        ax.text(0.2, lim+0.2, 'Y', color='white', fontsize=12, fontweight='bold')

    x_vals = np.linspace(-10, 10, 200)
    curr_A, curr_b = A.copy().astype(float), b.copy().astype(float)
    steps = [{'A': curr_A.copy(), 'b': curr_b.copy(), 'title': 'Raw 2x2 System', 'note': ''}]
    
    # Gaussian Elimination Logic (2D)
    n = 2
    for i in range(n):
        pivot = curr_A[i, i]
        curr_A[i] /= pivot
        curr_b[i] /= pivot
        steps.append({'A': curr_A.copy(), 'b': curr_b.copy(), 'title': f'Normalize R{i+1}', 'note': 'L_{'+str(i+1)+'} \\leftarrow L_{'+str(i+1)+'}/'+f'{pivot:.1f}'})
        for j in range(n):
            if i != j:
                factor = curr_A[j, i]
                curr_A[j] -= factor * curr_A[i]
                curr_b[j] -= factor * curr_b[i]
                steps.append({'A': curr_A.copy(), 'b': curr_b.copy(), 'title': f'Eliminate variable {i+1}', 'note': 'L_{'+str(j+1)+'} \\\\leftarrow L_{'+str(j+1)+'} - ('+f'{factor:.1f}'+')L_{'+str(i+1)+'}'})

    def update(frame):
        ax_graph.cla(); ax_matrix.cla(); ax_matrix.axis('off')
        style_2d_ax(ax_graph)
        info = steps[frame]
        colors = ['#0074D9', '#FF4136']
        for r in range(2):
            a, b_coef = info['A'][r]
            val_b = info['b'][r]
            if abs(b_coef) > 1e-4:
                ax_graph.plot(x_vals, (val_b - a*x_vals)/b_coef, color=colors[r], lw=3, alpha=0.8)
            else:
                ax_graph.axvline(val_b/a, color=colors[r], lw=3, alpha=0.8)
        
        try:
            sol = np.linalg.solve(A, b)
            ax_graph.scatter([sol[0]], [sol[1]], color='gold', s=200, zorder=100, edgecolors='white', linewidth=2)
        except: pass
        
        ax_graph.set_title(info['title'], fontweight='bold', color='white', fontsize=18, pad=10)
        curr_y = 0.95
        for i in range(max(0, frame - 4), frame + 1):
            if steps[i]['note']:
                ax_matrix.text(0.05, curr_y, steps[i]['note'], color='#FFEE00', fontsize=14, transform=ax_matrix.transAxes)
                curr_y -= 0.08
            mat, vec = steps[i]['A'], steps[i]['b']
            m_str = (f"[ {mat[0,0]:5.1f} {mat[0,1]:5.1f} | {vec[0]:5.1f} ]\n"
                     f"[ {mat[1,0]:5.1f} {mat[1,1]:5.1f} | {vec[1]:5.1f} ]")
            ax_matrix.text(0.05, curr_y, m_str, family='monospace', fontsize=14, va='top', transform=ax_matrix.transAxes, 
                           color='white', bbox=dict(facecolor='#000000', alpha=0.9, edgecolor='#555555', boxstyle='round,pad=0.5'))
            curr_y -= 0.22

    ani = animation.FuncAnimation(fig, update, frames=len(steps), interval=2000)
    ani.save(filename, writer='pillow', savefig_kwargs={'facecolor':'black'})
    plt.close(fig)
    print(f"Generated {filename}")

def create_gaussian_elimination_3d_gif(A, b, filename='gaussian_3d.gif'):
    '''
    Creates a high-end 3D animation of Gaussian Elimination and displays final matrix.
    '''
    matplotlib.use('Agg')
    
    plt.rcParams.update({
        'mathtext.fontset': 'cm',
        'font.family': 'serif',
        'text.color': 'white'
    })
    
    fig = plt.figure(figsize=(16, 12), facecolor='black')
    ax_graph = fig.add_subplot(1, 2, 1, projection='3d')
    ax_matrix = fig.add_subplot(1, 2, 2)
    
    def style_3d_ax(ax):
        ax.set_facecolor('black')
        ax.set_axis_off()
        ax.view_init(elev=25, azim=-45)
        lim = 8
        grid_ticks = np.arange(-lim, lim + 1, 2)
        for g in grid_ticks:
            ax.plot([g, g], [-lim, lim], [0, 0], color='white', lw=0.5, alpha=0.1)
            ax.plot([-lim, lim], [g, g], [0, 0], color='white', lw=0.5, alpha=0.1)
            ax.plot([g, g], [0, 0], [-lim, lim], color='white', lw=0.5, alpha=0.05)
            ax.plot([-lim, lim], [0, 0], [g, g], color='white', lw=0.5, alpha=0.05)
            ax.plot([0, 0], [g, g], [-lim, lim], color='white', lw=0.5, alpha=0.05)
            ax.plot([0, 0], [-lim, lim], [g, g], color='white', lw=0.5, alpha=0.05)
        ax.quiver(-lim, 0, 0, 2*lim + 2, 0, 0, color='white', lw=1, arrow_length_ratio=0.03, alpha=0.6)
        ax.quiver(0, -lim, 0, 0, 2*lim + 2, 0, color='white', lw=1, arrow_length_ratio=0.03, alpha=0.6)
        ax.quiver(0, 0, -lim, 0, 0, 2*lim + 2, color='white', lw=1, arrow_length_ratio=0.03, alpha=0.6)
        ax.text(lim+1, 0, 0, 'X', color='white', fontsize=12, fontweight='bold')
        ax.text(0, lim+1, 0, 'Y', color='white', fontsize=12, fontweight='bold')
        ax.text(0, 0, lim+1, 'Z', color='white', fontsize=12, fontweight='bold')

    curr_A, curr_b = A.copy().astype(float), b.copy().astype(float)
    steps = [{'A': curr_A.copy(), 'b': curr_b.copy(), 'title': 'Raw 3x3 System', 'note': ''}]
    
    n = 3
    for i in range(n):
        pivot = curr_A[i, i]
        if abs(pivot) < 1e-10:
            for k in range(i+1, n):
                if abs(curr_A[k, i]) > 1e-10:
                    curr_A[[i, k]] = curr_A[[k, i]]
                    curr_b[[i, k]] = curr_b[[k, i]]
                    steps.append({'A': curr_A.copy(), 'b': curr_b.copy(), 'title': f'Swap R{i+1} and R{k+1}', 'note': 'L_{'+str(i+1)+'} \\\\leftrightarrow L_{'+str(k+1)+'}'})
                    pivot = curr_A[i, i]
                    break
        curr_A[i] /= pivot
        curr_b[i] /= pivot
        steps.append({'A': curr_A.copy(), 'b': curr_b.copy(), 'title': f'Normalize R{i+1}', 'note': 'L_{'+str(i+1)+'} \\\\leftarrow L_{'+str(i+1)+'}/'+f'{pivot:.1f}'})
        for j in range(n):
            if i != j:
                factor = curr_A[j, i]
                curr_A[j] -= factor * curr_A[i]
                curr_b[j] -= factor * curr_b[i]
                steps.append({'A': curr_A.copy(), 'b': curr_b.copy(), 'title': f'Eliminate variable {i+1}', 'note': 'L_{'+str(j+1)+'} \\\\leftarrow L_{'+str(j+1)+'} - ('+f'{factor:.1f}'+')L_{'+str(i+1)+'}'})

    def plot_plane(ax, row_A, val_b, color, alpha=0.25):
        try:
            a, b_coef, c = row_A
            plim = 6
            grid_x, grid_y = np.meshgrid(np.linspace(-plim, plim, 10), np.linspace(-plim, plim, 10))
            if abs(c) > 0.1:
                ax.plot_surface(grid_x, grid_y, (val_b - a*grid_x - b_coef*grid_y)/c, color=color, alpha=alpha, shade=True, edgecolors=color, lw=0.3)
            elif abs(b_coef) > 0.1:
                grid_z = np.linspace(-plim, plim, 10)
                X, Z = np.meshgrid(np.linspace(-plim, plim, 10), grid_z)
                ax.plot_surface(X, (val_b - a*X)/b_coef, Z, color=color, alpha=alpha, shade=True, edgecolors=color, lw=0.3)
            elif abs(a) > 0.1:
                grid_z = np.linspace(-plim, plim, 10)
                Y, Z = np.meshgrid(np.linspace(-plim, plim, 10), grid_z)
                ax.plot_surface(np.full_like(Y, val_b/a), Y, Z, color=color, alpha=alpha, shade=True, edgecolors=color, lw=0.3)
        except: pass

    def update(frame):
        ax_graph.cla(); ax_matrix.cla(); ax_matrix.axis('off')
        style_3d_ax(ax_graph)
        info = steps[frame]
        colors = ['#0074D9', '#FF4136', '#2ECC40']
        for r in range(3): plot_plane(ax_graph, info['A'][r], info['b'][r], colors[r])
        try:
            sol = np.linalg.solve(A, b)
            ax_graph.scatter([sol[0]], [sol[1]], [sol[2]], color='gold', s=250, zorder=100, edgecolors='white', linewidth=2)
        except: pass
        lim = 8
        ax_graph.set_xlim(-lim, lim); ax_graph.set_ylim(-lim, lim); ax_graph.set_zlim(-lim, lim)
        ax_graph.set_title(info['title'], fontweight='bold', color='white', fontsize=18, pad=10)
        curr_y = 0.95
        for i in range(max(0, frame - 3), frame + 1):
            if steps[i]['note']:
                ax_matrix.text(0.05, curr_y, steps[i]['note'], color='#FFEE00', fontsize=15, transform=ax_matrix.transAxes)
                curr_y -= 0.06
            mat, vec = steps[i]['A'], steps[i]['b']
            m_str = (f"[ {mat[0,0]:5.1f} {mat[0,1]:5.1f} {mat[0,2]:5.1f} | {vec[0]:5.1f} ]\n"
                     f"[ {mat[1,0]:5.1f} {mat[1,1]:5.1f} {mat[1,2]:5.1f} | {vec[2]:5.1f} ]\n"
                     f"[ {mat[2,0]:5.1f} {mat[2,1]:5.1f} {mat[2,2]:5.1f} | {vec[2]:5.1f} ]")
            ax_matrix.text(0.05, curr_y, m_str, family='monospace', fontsize=13, va='top', transform=ax_matrix.transAxes, 
                           color='white', bbox=dict(facecolor='#000000', alpha=0.9, edgecolor='#555555', boxstyle='round,pad=0.5'))
            curr_y -= 0.22

    ani = animation.FuncAnimation(fig, update, frames=len(steps), interval=2000)
    ani.save(filename, writer='pillow', savefig_kwargs={'facecolor':'black'})
    plt.close(fig)
    print(f"Generated {filename}")
