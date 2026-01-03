# 📐 Linear Algebra: Goal-Based Journey

## 🧭 How to use this Roadmap
1.  **Start with the "Why":** Read the "Intuition" section first. If it doesn't click, Copy/Paste the **Geometric Storyteller** prompt from `../AGENTS.md` into your AI assistant.
2.  **Build the Tool:** The "Application" section is not optional. You must write the code to understand the math. If stuck, use the **Pragmatic Engineer** agent.
3.  **Connect to AI:** Once you've built the tool, ask the **AI Researcher** agent: *"How is this concept used in Transformers/LLMs?"*

---

## 🎯 Goal 0: The Infrastructure of Data
### I. The Math (Intuition)
*   **Basis:** The "Coordinate System" or the "Interface" defining your space.
*   **Column Space:** The set of all reachable outputs. If your data isn't here, the model can't "see" it.
*   **Null Space (Kernel):** The "Black Hole." Inputs that result in zero output (hidden redundancy).
*   **Rank:** The count of dimensions in the Column Space. 
    *   *Tool:* **Gaussian Elimination** (The "Refactoring" algorithm used to find redundancy).
*   **Tensors (Intro):** The "Multi-dimensional Array." Simply understanding that a Scalar=0D, Vector=1D, and Matrix=2D.

### II. The Application (Simple Project)
*   **The Data Quality Auditor:**
    *   Create a matrix with a known redundant column.
    *   Find its **Column Space** (Range) and **Null Space** (Kernel) using NumPy.
    *   **Goal:** Write a tool that detects if a specific "input signal" (vector) will be completely ignored (squashed to zero) by your system.

---

## 🎯 Goal 1: The "Similar Item" Finder
### I. The Math (Intuition)
*   **Vector as a State:** Points in space representing object properties.
*   **Vector Normalization:** Turning any vector into a **Unit Vector** (Direction > Magnitude).
*   **The Dot Product:** Geometric "Projection." 
*   **Cosine Similarity:** Using normalized vectors to find the angle between two items.

### II. The Application (Simple Project)
*   **The Movie Matcher:** 
    *   Normalize movie vectors to unit length.
    *   Calculate similarity using the dot product.
    *   **Goal:** Output the top 3 matches and prove why $99\%$ similarity is better than a distance of $0.1$.

---

## 🎯 Goal 2: The "Developer's Utility Belt"
### I. The Math (Intuition)
*   **The Transpose:** Flip data to match dimensions.
*   **Gaussian Elimination:** The "Refactoring" algorithm. Untangling interdependent variables into a clear hierarchy (Upper Triangular Form).
*   **The Inverse ($A^{-1}$):** The "Undo" button. Used for solving $Ax=b$.
*   **Matrix Normalization (Feature Scaling):** Squashing data columns into a `[0, 1]` or `[-1, 1]` range.
*   **Special Matrices:** Identity (No-Op), Diagonal (Scaling), Orthogonal (Rotation).

### II. The Application (Simple Project)
*   **[2.1: Gaussian Elimination](LinearAlgebra/2_UtilityBelt/2.1_Gaussian_Elimination.ipynb):**
    *   Create a simple system of 2 equations (e.g., $2x + 3y = 8$).
    *   Represent it as a matrix and solve it using `np.linalg.inv` or `np.linalg.solve`.
    *   **Goal:** Build a "Recipe Solver" that tells you the exact inputs needed to reach a specific target output.

---

## 🎯 Goal 3: The "Grid Warper"
### I. The Math (Intuition)
*   **Matrix as a Function:** A "machine" that warps the coordinate system.
*   **Matrix Multiplication:** "Chaining Functions" together.
*   **The Determinant:** Measuring the "inflation" or "deflation" of space.

### II. The Application (Simple Project)
*   **2D Sprite Transformer:**
    *   Apply a **Rotation Matrix** and a **Scaling Matrix** to a 2D shape.
    *   **Goal:** Visualize the shape being rotated 45 degrees and scaled by 2x.

---

## 🎯 Goal 4: The "Skeleton" of Data
### I. The Math (Intuition)
*   **Eigenvectors:** The "fixed axes" that only stretch during transformation.
*   **Spectral Decomposition:** Breaking symmetric data into its core traits.
*   **SVD (Singular Value Decomposition):** Breaking *any* matrix into its core "Rotation-Scale-Rotation" components.

### II. The Application (Simple Project)
*   **Black-and-White Image Compressor:**
    *   Run `np.linalg.svd` on an image.
    *   Reconstruct it using the top 10 singular values.
    *   **Goal:** Achieve high-quality image reconstruction with $90\%$ data reduction.

---

## 🎯 Goal 5: The AI Multi-Dimensional Leap
### I. The Math (Intuition)
*   **Broadcasting:** How different tensor shapes interact mathematically.
*   **Reshaping & Permuting:** Changing the "view" of data without changing the bytes.
*   **Tensor Rank vs. Matrix Rank:** Clarifying terminalogy in AI libraries.
*   **Contraction:** Generalizing the Dot Product to high dimensions.

### II. The Application (Simple Project)
*   **The Image Batch Processor:**
    *   Create a 4D Tensor `[Batch, Height, Width, Channels]`.
    *   Convert to greyscale using channel contraction.
    *   Use **Broadcasting** for batch-wise brightness adjustment.
    *   **Goal:** Process 1,000 images simultaneously using pure Tensor math.

---

## 🚀 Capstone Project: The "Eigen-Brain" Face Recognizer
**Objective:** Build a system that can "learn" what a set of faces looks like and recognize a person it has seen before.

### Tasks:
1.  **Data Assembly:** Load a dataset of 100 faces as a 3D Tensor.
2.  **Normalization (Goal 1 & 2):** Compute the "Average Face" and subtract it from all others (Mean-centering).
3.  **Dimension Reduction (Goal 4):** Use SVD to find the top 20 "Eigenfaces" (The high-rank basis vectors of the face space).
4.  **Projection (Goal 0 & 3):** Project each person's face onto this new, compressed "Eigen-Basis."
5.  **Recognition (Goal 1):** When a new photo comes in, project it and use **Cosine Similarity** to find the closest "Eigen-Vector" in your database.

**Goal:** Correcting identifying a person from a noisy or slightly transformed image.
