
import streamlit as st
import math
import statistics

st.set_page_config(page_title="Zino Calculator", page_icon="🧮")

st.title("🧮 Zino Calculator")
st.write("Welcome, Scholar! Let's calculate.")

operation = st.selectbox(
    "Choose an operation",
    [
        "Addition",
        "Subtraction",
        "Division",
        "Multiplication",
        "Square Root",
        "Modulus",
        "Variance",
        "Standard Deviation",
        "Factorial"
    ]
)

if operation in [
    "Addition", "Subtraction", "Division",
    "Multiplication", "Modulus"
]:
    a = st.number_input("Enter first number")
    b = st.number_input("Enter second number")

elif operation == "Square Root":
    a = st.number_input("Enter your number")

elif operation == "Factorial":
    a = st.number_input(
        "Enter a whole number",
        min_value=0,
        step=1
    )

elif operation in ["Variance", "Standard Deviation"]:
    scores_input = st.text_input(
        "Enter scores separated by commas",
        placeholder="10, 20, 30, 40"
    )

if st.button("Calculate"):
    try:
        if operation == "Addition":
            st.success(f"Answer: {a + b}")

        elif operation == "Subtraction":
            st.success(f"Answer: {a - b}")

        elif operation == "Division":
            if b == 0:
                st.error("Denominator cannot be zero.")
            else:
                st.success(f"Answer: {a / b}")

        elif operation == "Multiplication":
            st.success(f"Answer: {a * b}")

        elif operation == "Square Root":
            if a < 0:
                st.error("Cannot calculate the real square root of a negative number.")
            else:
                st.success(f"Square root: {math.sqrt(a)}")

        elif operation == "Modulus":
            if b == 0:
                st.error("Denominator cannot be zero.")
            else:
                st.success(f"Answer: {a % b}")

        elif operation == "Factorial":
            st.success(f"Factorial: {math.factorial(int(a))}")

        elif operation in ["Variance", "Standard Deviation"]:
            scores = [
                float(x.strip())
                for x in scores_input.split(",")
                if x.strip()
            ]

            if len(scores) < 2:
                st.error("Enter at least two scores.")

            elif operation == "Variance":
                st.success(
                    f"Variance: {statistics.variance(scores)}"
                )

            else:
                st.success(
                    f"Standard deviation: {statistics.stdev(scores)}"
                )

    except ValueError:
        st.error("Please enter valid numbers.")

st.divider()
st.caption("Zino Calculator | Built with Python and Streamlit")
          
