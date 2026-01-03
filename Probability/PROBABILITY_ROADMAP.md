# 🎲 Probability: Goal-Based Journey

## 🧭 How to use this Roadmap
1.  **Start with the "Why":** Read the "Intuition" section first. If it doesn't click, Copy/Paste the **Geometric Storyteller** prompt from `../AGENTS.md` into your AI assistant.
2.  **Build the Tool:** The "Application" section is not optional. You must write the code to understand the math. If stuck, use the **Pragmatic Engineer** agent.
3.  **Connect to AI:** Once you've built the tool, ask the **AI Researcher** agent: *"How is this concept used in Bayesian Inference/Classification?"*

---

## 🎯 Goal 1: The "Evidence" Machine
### I. The Math (Intuition)
*   **Conditional Probability:** Understanding that the probability of "B" changes if we already know "A" is true.
*   **Bayes' Theorem:** Prior Belief (what I thought) + Likelihood (what the data says) = Updated Belief.
*   **Inference:** Using math to "guess" the cause of an observation.

### II. The Application (Simple Project)
*   **Simple Keyword Spam Detector:**
    *   Create a count of how many times the word "Buy" appears in Spam vs. Real emails.
    *   Use Bayes' Theorem to calculate: "If an email has the word 'Buy', what is the % chance it is Spam?"
    *   **Goal:** Build a function that takes a word and returns a "Spam Probability Score."

---

## 🎯 Goal 2: The "Normal" Detector
### I. The Math (Intuition)
*   **The Gaussian (Normal) Distribution:** Visualizing the "Bell Curve" where most data clusters around the center.
*   **Standard Deviation:** A measure of "Spread." How far away is a data point from the "typical" experience?
*   **The 68-95-99.7 Rule:** Knowing that anything 3 standard deviations away is extremely rare.

### II. The Application (Simple Project)
*   **Server Outlier Monitor:**
    *   Generate a list of 100 "normal" server response times (e.g., around 20ms).
    *   Randomly insert a "spike" of 500ms.
    *   Calculate the Mean and Standard Deviation of the list.
    *   **Goal:** Write a script that automatically "flags" the 500ms spike as an anomaly because it's too many standard deviations away.

---

## 🎯 Goal 3: The "Surprise" Factor
### I. The Math (Intuition)
*   **Entropy:** A measure of how "messy" or "unpredictable" a source of data is.
*   **Information Gain:** How much "Info" do we get from a specific data point?
*   **Probability Chains:** The idea that the "next" event depends on the probabilities of the "current" state.

### II. The Application (Simple Project)
*   **The "Next Character" Suggester:**
    *   Read a single paragraph of text. 
    *   Calculate the probability of which character follows another (e.g., 't' is often followed by 'h').
    *   **Goal:** Create a "Typing Assistant" that suggests the most likely next three characters based on the current letter you typed.
 
                                  
