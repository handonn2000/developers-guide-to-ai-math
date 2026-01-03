# ⚡ Developer's Guide to AI Math

> **Building the mathematical foundation of AI without the dry formalism.**  
> *For Software Engineers, by Software Engineers.*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status: Active](https://img.shields.io/badge/Status-Active_Development-green.svg)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)]()

---

## 🔍 Why this Repository?

Most "Math for AI" courses fall into two traps:
1.  **Too Academic:** Endless proofs, Greek letters without context, and manual calculation drills.
2.  **Too Surface Level:** "Just import Scikit-Learn."

**This repository is the middle path.** We treat Math as a **Dependency** that needs to be understood, debugged, and optimized. We use **Code** as our notation and **Visualization** as our proof.

**Our Philosophy:**
*   **Don't Solve, Understand:** You don't need to manually invert a $4 \times 4$ matrix. You need to understand *what* an inverse implies about the data.
*   **Visual Intuition > Formulas:** If you can't visualize it, you don't understand it.
*   **Code is the Ultimate Test:** If you can code it from scratch (NumPy), you own it.

---

## 🗺️ The Roadmaps

We have broken down the "Math Monolith" into actionable, goal-based roadmaps. Each roadmap is designed to move you from **"What is this?"** to **"I can build this."**

| Module | Status | Description |
| :--- | :--- | :--- |
| **1. [Linear Algebra](./LinearAlgebra/LINEAR_ALGEBRA_ROADMAP.md)** | 🟢 **In Progress** | The "Data Structures" of AI. Vectors, Matrices, Spaces, and Transformations. |
| **2. [Calculus](./Calculus/CALCULUS_ROADMAP.md)** | 🟡 Planned | The "Optimization Engine". Gradients, Backprop, and Learning. |
| **3. [Probability](./Probability/PROBABILITY_ROADMAP.md)** | 🟡 Planned | The "Uncertainty Layer". Distributions, Bayes, and Inference. |

---

## 🤖 AI-Assisted Learning

You are not learning alone. This repository is designed to be used with modern AI Assistants. We have created specific **System Prompts** to turn ChatGPT/Claude/Gemini into the perfect specific tutors for this curriculum.

*   Need to see it? Invoke **The Geometric Storyteller**.
*   Need to code it? Invoke **The Pragmatic Engineer**.
*   Need to connect it to Deep Learning? Invoke **The AI Researcher**.

👉 **[Get the Agent Prompts Here](./AGENTS.md)**

---

## 📂 Project Structure & Tech Stack

This project uses **Jupyter Notebooks** for the core content and **Python/Manim/Matplotlib** for visualizations.

```bash
Math/
├── AGENTS.md                       # 🤖 Prompts to configure your AI Tutors
├── TEACHER.md                      # 🍎 The core philosophy of this course
├── LinearAlgebra/                  # 💻 Code & Notebooks
│   ├── LINEAR_ALGEBRA_ROADMAP.md   # 🗺️ Detailed guide for Module 1
│   ├── 0_Infrastructure/           # Basics: Basis, Span, Rank
│   └── ...
├── Calculus/                       # 🚧 Module 2
│   └── CALCULUS_ROADMAP.md         # 🗺️ Detailed guide for Module 2
├── Probability/                    # 🚧 Module 3
│   └── PROBABILITY_ROADMAP.md      # 🗺️ Detailed guide for Module 3
└── requirements.txt                # 📦 Dependencies
```

### 🚀 Quick Start

1.  **Clone the Repo**
    ```bash
    git clone https://github.com/yourusername/developers-guide-to-ai-math.git
    cd developers-guide-to-ai-math
    ```

2.  **Set up the Environment**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Start Learning**
    ```bash
    jupyter notebook
    # Open "LinearAlgebra/0_Infrastructure/0.1_Vectors_and_Matrices.ipynb"
    ```

---

## 🤝 Contributing

We welcome contributions from the community! Specifically, we are looking for:
*   **Visualizations:** New scripts (Matplotlib/Manim) that make abstract concepts "click".
*   **Analogies:** Better explanations that map math concepts to software engineering terms.
*   **Real-world Examples:** Simple implementations of AI components (e.g., a toy recommender system) using just the math concepts covered.

Please read `TEACHER.md` before contributing to ensure alignment with the visual/intuition-first philosophy.

---

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

*"Mathematics is not about numbers, equations, computations, or algorithms: it is about understanding." — William Paul Thurston*
