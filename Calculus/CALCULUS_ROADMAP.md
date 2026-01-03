# 📈 Calculus: Goal-Based Journey

## 🧭 How to use this Roadmap
1.  **Start with the "Why":** Read the "Intuition" section first. If it doesn't click, Copy/Paste the **Geometric Storyteller** prompt from `../AGENTS.md` into your AI assistant.
2.  **Build the Tool:** The "Application" section is not optional. You must write the code to understand the math. If stuck, use the **Pragmatic Engineer** agent.
3.  **Connect to AI:** Once you've built the tool, ask the **AI Researcher** agent: *"How is this concept used in Backpropagation/Training?"*

---

## 🎯 Goal 1: The "Downward Compass"
### I. The Math (Intuition)
*   **Sensitivity Analysis:** The derivative is just a measure of how much `y` nudges if you shake `x` a little.
*   **The Gradient:** In a multi-variable world, the gradient is the compass that always points "Uphill." 
*   **Directional Descent:** To find the minimum, you simply follow the compass in the *opposite* direction.

### II. The Application (Simple Project)
*   **The "Valley Finder":**
    *   Define a simple mathematical "bowl" function: `f(x) = x^2`.
    *   Write a loop that calculates the slope at your current position and takes a small step "downhill."
    *   **Goal:** Print the values of `x` as they move from `x=10` to `x=0`.

---

## 🎯 Goal 2: The "Nested Gears" (Chain Rule)
### I. The Math (Intuition)
*   **Partial Derivatives:** Learning to focus on changing one "knob" (variable) at a time while everything else stays still.
*   **The Chain Rule:** Visualizing nested functions as gears. If gear A turns gear B, and B turns C, how does C react to A?
*   **Automatic Differentiation:** The logic of how computers track these "gear ratios" automatically.

### II. The Application (Simple Project)
*   **The "Gradient Tracker":**
    *   Build a tiny `Value` class that stores a number and its "derivative" (gradient).
    *   Implement addition and multiplication for this class so that it automatically updates the derivative using the Power/Chain rule.
    *   **Goal:** Calculate the derivative of `y = (3x + 2)^2` without doing the math by hand.

---

## 🎯 Goal 3: Making a Machine "Learn"
### I. The Math (Intuition)
*   **Loss Functions:** Mathematically defining "Failure." (e.g., how far is my prediction from the truth?).
*   **Backpropagation:** The process of using the Chain Rule to "blame" certain weights in a model for the final error.
*   **Weight Updates:** Shifting parameters by a tiny amount (the Learning Rate) to reduce the loss.

### II. The Application (Simple Project)
*   **The "Single Nerve" Predictor:**
    *   Create a "model" that is just one weight: `y = weight * x`.
    *   Give it a tiny dataset (e.g., `x=1, y=2`, `x=2, y=4`).
    *   Use gradients to "train" the weight to become `2`.
    *   **Goal:** Watch the weight "learn" to map Celsius to Fahrenheit or a similar linear relationship.
                                  
