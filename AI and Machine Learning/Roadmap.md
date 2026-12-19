# Phase 1: Functions, Graphs, and Equations (The Setup)
Before jumping into rates of change, you need to understand how different functions behave and how to visualize them.

- [ ] **Quadratic Equations & Graphs:** 
  - Review how to solve quadratic equations ($ax^2 + bx + c = 0$).
  - Understand their graphical representations (parabolas), which are vital for visualizing cost functions in ML.
- [ ] **Logarithmic & Exponential Functions:** 
  - Study the exponential function $f(x) = e^x$ and its inverse, the logarithmic function $f(x) = \log_a x$.
  - Memorize key log properties, especially the product rule: $\log_a(xy) = \log_a|x| + \log_a|y|$ and the power rule: $\log_a(x^n) = n \log_a|x|$. 
  - **ML Connection:** Logarithms are heavily used in ML loss functions (like cross-entropy) because they help manage very small probabilities without numerical underflow.

## Phase 2: Differentiation (Optimization Foundation)
Differentiation measures the instantaneous rate of change of a function. In ML, this is how models "learn" by calculating gradients to minimize errors.

- [ ] **Limits and First Principles:** 
  - Grasp the intuitive idea of a limit. 
  - Understand the "First Principle of Derivative": $f'(x) = \lim_{h\to 0} \frac{f(x+h) - f(x)}{h}$. This geometrically represents the slope of the tangent to the curve.
- [ ] **Algebra of Derivatives:** 
  - Learn the standard formulas for differentiating polynomials, exponentials, and logarithms.
  - Master the Product Rule (Leibnitz rule): $(uv)' = u'v + uv'$.
  - Master the Quotient Rule: $\frac{d}{dx}(\frac{u}{v}) = \frac{u'v - uv'}{v^2}$.
- [ ] **The Chain Rule (Crucial for ML):**
  - Learn to differentiate composite functions using the Chain Rule: $\frac{d}{dx}(f(g(x))) = f'(g(x)) \cdot g'(x)$. 
  - **ML Connection:** The Chain Rule is the exact mathematical mechanism behind **Backpropagation**, the algorithm used to train neural networks.

## Phase 3: Integration (Accumulation & Area)
Integration is the inverse process of differentiation. It is used in ML primarily within probability (for continuous random variables) and calculating areas.

- [ ] **Indefinite Integrals (Antiderivatives):**
  - Understand that integrating a function finds a family of curves: $\int f(x) dx = F(x) + C$, where $C$ is the constant of integration.
- [ ] **Methods of Integration:**
  - **Substitution:** Learn to simplify complex integrals by substituting variables ($y = f(x)$ or $x = g(y)$).
  - **Integration by Parts:** Learn to integrate the product of two functions.
- [ ] **Definite Integrals & The Fundamental Theorem:**
  - Learn how to evaluate integrals between a lower limit $a$ and an upper limit $b$. 
  - Understand that the definite integral represents the **area under the curve** bounded by the x-axis and the limits.
  - Grasp the Second Fundamental Theorem of Calculus: $\int_a^b f(x) dx = F(b) - F(a)$.

## Phase 4: Probability (Handling Uncertainty)
AI models rarely output absolute certainties; they output probabilities. Because you already know set theory, this section will feel like a natural extension.

- [ ] **Axiomatic Probability Basics:**
  - Review sample spaces, mutually exclusive events ($A \cap B = \phi$), and exhaustive events ($A \cup B = S$).
- [ ] **Conditional Probability:**
  - Learn how the probability of an event changes when another event has already occurred: $P(E|F) = \frac{P(E \cap F)}{P(F)}$.
- [ ] **Multiplication Rule & Independence:**
  - Study the simultaneous occurrence of events: $P(E \cap F) = P(E) \cdot P(F|E)$.
  - Understand independent events where $P(E \cap F) = P(E) \cdot P(F)$.
- [ ] **Bayes' Theorem (Crucial for ML):**
  - Learn the formula for the probability of "causes" (reverse probability).
  - Master the formula: $P(E_i|A) = \frac{P(E_i)P(A|E_i)}{\sum P(E_j)P(A|E_j)}$.
  - **ML Connection:** This is the foundation of probabilistic modeling and algorithms like Naive Bayes classifiers.

***
# Chapter 13: Quadratic Equations

- [ ] 13.1 Introduction
- [ ] 13.2 Some useful definitions and results
- [ ] 13.3 Quadratic Equation
- [ ] 13.4 **Quadratic equations with real coefficients**
- [ ] 13.5 **Quadratic equations with complex coefficients**

# Chapter 6: Graphical Representations

- [ ] 6.1 Introduction
- [ ] 6.2 **Graph of sine function**
- [ ] 6.3 **Graph of cosine function**
- [ ] 6.4 Graph of tangent function
- [ ] 6.5 Graph of cosecant function
- [ ] 6.6 Graph of cotangent function
- [ ] 6.7 Graph of secant function

# Chapter 12: Limits and Derivatives (Foundation of Differentiation)

- [ ] 12.1 Introduction
- [ ] 12.2 **Intuitive Idea of Derivatives**
- [ ] 12.3 Limits
- [ ] 12.4 Limits of Trigonometric Functions
- [ ] 12.5 **Derivatives**

# Chapter 5: Continuity and Differentiability (Advanced Differentiation & Logarithms)

- [ ] 5.1 Introduction
- [ ] 5.2 Continuity
- [ ] 5.3 Differentiability
- [ ] 5.4 **Exponential and Logarithmic Functions**
- [ ] 5.5 **Logarithmic Differentiation**
- [ ] 5.6 Derivatives of Functions in Parametric Forms
- [ ] 5.7 **Second Order Derivative**

# Chapter 18: Indefinite Integrals

- [ ] 18.1 **Primitive or Antiderivative**
- [ ] 18.2 Indefinite Integral
- [ ] 18.3 Fundamental Integration Formulas
- [ ] 18.4 Some standard results on Integration
- [ ] 18.5 Geometrical interpretation of Indefinite Integral
- [ ] 18.6 **Comparison between Differentiation and Integration**
- [ ] 18.7 **Methods of Integration**
- [ ] 18.8 **Integration by Substitution**
- [ ] 18.9 Evaluation of integrals by using trigonometric substitutions
- [ ] 18.11 **Integration by Parts**
- [ ] 18.13 Integration of Rational algebraic functions by using Partial fractions

# Chapter 13: Statistics

_(Note: With the addition of your new sources, the chapter on Statistics is now available!)_

- [ ] 13.1 Introduction
- [ ] 13.2 **Measures of Dispersion**
- [ ] 13.3 Range
- [ ] 13.4 Mean Deviation
- [ ] 13.5 **Variance and Standard Deviation**

# Chapters 13 & 14: Probability

- [ ] 14.1 Event
- [ ] 14.2 Axiomatic Approach to Probability
- [ ] 13.1 Introduction
- [ ] 13.2 **Conditional Probability**
- [ ] 13.3 **Multiplication Theorem on Probability**
- [ ] 13.4 **Independent Events**
- [ ] 13.5 **Bayes' Theorem**

# Phase 5: Linear Algebra (Data Representation & Neural Networks)
_Matrices are how datasets are stored and how neural networks process weights and inputs._

**Chapter 3 & 4: Algebra of Matrices**
- [ ] 3.2 / 4.1 Matrix (Introduction and basics)
- [ ] 3.3 / 4.2 Types of Matrices
- [ ] 4.4 Addition of Matrices & 4.6 Subtraction of Matrices
- [ ] 4.5 Multiplication of a Matrix by a Scalar
- [ ] 4.7 Multiplication of Matrices (Crucial for neural network layers)
- [ ] 3.5 / 4.8 Transpose of a Matrix
- [ ] 3.6 / 4.9 Symmetric and Skew-symmetric Matrices

**Chapter 4 & 5: Determinants**
- [ ] 4.2 / 5.1 Determinants
- [ ] 4.4 / 5.3 Minors and Cofactors
- [ ] 5.4 Properties of Determinants

**Chapter 6: Adjoint and Inverse of a Matrix**
- [ ] 6.1 Adjoint and Inverse of a Matrix
- [ ] 7.1 Solution of Simultaneous Linear Equations (Using matrix methods)

### Phase 6: Advanced Calculus & Optimization (Model Training)
_This section expands on differentiation to help you understand how AI models minimize errors (Gradient Descent)._

**Chapter 11: Higher Order Derivatives**
- [ ] 11.1 Definition and Notations (Second-order derivatives)

**Chapter 16: Increasing and Decreasing Functions**
- [ ] 16.1 Introduction & 16.3 Some Definitions
- [ ] 16.4 Necessary and Sufficient conditions for Monotonicity

**Chapter 17: Maxima and Minima (The Core of Loss Minimization)**
- [ ] 17.2 Maximum and Minimum values of a function in its domain
- [ ] 17.3 Local Maxima and Local Minima
- [ ] 17.4 First Derivative test for Local maxima and minima
- [ ] 17.5 Higher order Derivative test

### Phase 7: Vector Algebra (Feature Spaces & Distance Metrics)
_Vectors are used to represent data points (features) in space. This is essential for algorithms like Support Vector Machines (SVM) and K-Nearest Neighbors._

**Chapter 10: Vector Algebra**
- [ ] 10.2 Some Basic Concepts (Magnitude and direction)
- [ ] 10.3 Types of Vectors
- [ ] 10.4 Addition of Vectors
- [ ] 10.5 Multiplication of a Vector by a Scalar
- [ ] 10.6 Product of Two Vectors (Dot products and Cross products - crucial for calculating similarities between data points)

### Phase 8: Advanced Optimization & Combinatorics (Algorithm Constraints)
_Linear programming helps in understanding constrained optimization, while combinatorics is deeply tied to advanced probability._

**Chapter 12: Linear Programming**
- [ ] 12.1 Introduction to Linear Programming
- [ ] 12.2 Linear Programming Problem and its Mathematical Formulation

**Chapters 15 & 16: Permutations and Combinations**
- [ ] 15.2 Fundamental Principles of Counting
- [ ] 15.3 Permutations
- [ ] 16.2 Combinations
- [ ] 16.4 Practical problems on combinations
