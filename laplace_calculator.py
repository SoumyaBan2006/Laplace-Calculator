import streamlit as st
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)
st.set_page_config(
    page_title="Laplace Calculator",
    page_icon="📐",
    layout="centered",
)
# allow natural math inputs like 2t and t^2
transformations = standard_transformations + (
    implicit_multiplication_application,
    convert_xor,
)
# positive=True helps sympy simplify out the Heaviside step function
t = sp.symbols("t", real=True, positive=True)
s = sp.symbols("s")

# fixes copy-pasted unicode minus signs
def clean_text(raw_text: str) -> str:
    return raw_text.strip().replace("−", "-")

def solve_laplace(text: str):
    expr = parse_expr(
        clean_text(text),
        local_dict={"t": t, "s": s, "e": sp.E},
        transformations=transformations,
    )
    # catch s-domain inputs entered in laplace mode
    if s in expr.free_symbols:
        raise ValueError("Input contains 's'. Please enter a time-domain function in 't', or switch to Inverse Laplace Transform.")
    
    # noconds=True returns just F(s) without convergence conditions
    result = sp.laplace_transform(expr, t, s, noconds=True)
    return expr, result

def solve_inverse_laplace(text: str):
    expr = parse_expr(
        clean_text(text),
        local_dict={"s": s, "t": t, "e": sp.E},
        transformations=transformations,
    )
    # catch t-domain inputs entered in inverse mode
    if t in expr.free_symbols:
        raise ValueError("Input contains 't'. Please enter a frequency-domain function in 's', or switch to Laplace Transform.")
    
    partial_frac = sp.apart(expr, s)
    result = sp.inverse_laplace_transform(expr, s, t)
    return expr, partial_frac, result

# sidebar with syntax tips and demo formulas
with st.sidebar:
    st.header("Quick Syntax Guide")
    st.markdown(
        """
- **Powers:** Use `^` or `**` (e.g., `t^2`)
- **Multiplication:** `2t` or `2*t` both work
- **Exponential:** `e^(-2t)` or `exp(-2*t)`
- **Trig / Hyperbolic:** `sin(3t)`, `cos(2t)`, `sinh(t)`
        """
    )
    st.divider()
    st.subheader("Sample Formulas")
    st.caption("Laplace Transform f(t):")
    st.code("e^(-2t)*sin(3t)", language="text")
    st.code("t^3 + cos(4t)", language="text")
    st.caption("Inverse Laplace F(s):")
    st.code("1/(s*(s+2))", language="text")
    st.code("3/((s+2)^2 + 9)", language="text")

# main app layout
st.title("Laplace & Inverse Laplace Calculator")
st.caption("Symbolic Computation Engine built with Python, SymPy & Streamlit")
st.divider()

mode = st.radio(
    "Select Mode:",
    ["Laplace Transform", "Inverse Laplace Transform"],
    horizontal=True,
)
# update input label and placeholder based on selected mode
placeholder = "e.g., e^(-2t)*sin(3t)" if mode == "Laplace Transform" else "e.g., 1/(s*(s+2))"
label = "Enter time-domain function f(t):" if mode == "Laplace Transform" else "Enter frequency-domain function F(s):"
user_input = st.text_input(label, placeholder=placeholder)

if st.button("Calculate", type="primary"):
    if not user_input.strip():
        st.warning("Please enter a mathematical function first.")
    else:
        try:
            with st.container(border=True):
                if mode == "Laplace Transform":
                    expr, result = solve_laplace(user_input)
                    st.markdown("**Input $f(t)$:**")
                    st.latex(sp.latex(expr))
                    st.divider()
                    st.markdown("**Laplace Transform $F(s)$:**")
                    st.latex(sp.latex(result))
                else:
                    expr, partial_frac, result = solve_inverse_laplace(user_input)
                    st.markdown("**Input $F(s)$:**")
                    st.latex(sp.latex(expr))
                    st.divider()
                    st.markdown("**Partial Fraction Expansion:**")
                    st.latex(sp.latex(partial_frac))
                    st.divider()
                    st.markdown("**Inverse Laplace Transform $f(t)$:**")
                    st.latex(sp.latex(result))
        except Exception as err:
            st.error(f"Could not solve that expression. Check your syntax! (Details: {err})")