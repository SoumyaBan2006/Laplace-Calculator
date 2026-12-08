# Laplace & Inverse Laplace Calculator

An interactive web-based calculator for computing symbolic **Laplace Transforms** and **Inverse Laplace Transforms**, built with Python, SymPy, and Streamlit.

## Features
- **Forward & Inverse Transforms:** Computes exact symbolic transformations between the time domain $f(t)$ and frequency domain $F(s)$.
- **Partial Fraction Expansion:** Automatically displays the intermediate partial fraction breakdown for Inverse Laplace transforms.
- **Natural Math Input:** Supports human-friendly notation like `2t`, `t^2`, and `e^(-2t)` alongside standard Python syntax.
- **Domain & Input Validation:** Catches empty inputs, fixes copy-pasted minus signs, and warns if the wrong variable (`t` vs `s`) is used for the selected mode.
- **LaTeX Output:** Renders inputs and results in clean, textbook-style mathematical notation.

## Tech Stack
- **Python 3**
- **SymPy** (Symbolic mathematics & parsing)
- **Streamlit** (Web interface & LaTeX rendering)

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/SoumyaBan2006/Laplace-Calculator.git](https://github.com/SoumyaBan2006/Laplace-Calculator.git)
   cd Laplace-Calculator
   ```

2. Install the required libraries:
   ```bash
   pip install sympy streamlit
   ```

3. Launch the app:
   ```bash
   streamlit run laplace_calculator.py
   ```

## Example Inputs

| Mode | Input | Output |
| :--- | :--- | :--- |
| **Laplace Transform** | `e^(-2t)*sin(3t)` | $\frac{3}{(s + 2)^2 + 9}$ |
| **Laplace Transform** | `t^3 + cos(4t)` | $\frac{6}{s^4} + \frac{s}{s^2 + 16}$ |
| **Inverse Laplace** | `1/(s*(s+2))` | $\frac{1}{2} - \frac{e^{-2t}}{2}$ |
| **Inverse Laplace** | `3/((s+2)^2 + 9)` | $e^{-2t}\sin(3t)$ |
