import streamlit as st
from src.classifier import classify
from src.duty import calculate_duty

st.title("AI Customs & Tariff Assistant")
st.write("Type a product description to predict its HS code and estimate import duty.")

product = st.text_input("Product description")
value = st.number_input("Goods value (USD)", min_value=0.0)
freight = st.number_input("Freight (USD)", min_value=0.0)
insurance = st.number_input("Insurance (USD)", min_value=0.0)

if st.button("Classify") and product:
    results = classify(product)
    best = results[0]

    st.subheader(f"Predicted HS code: {best['hs_code']}")
    st.write(best["description"])
    st.write(f"Duty rate: {best['duty_rate']}%")
    st.write(f"Confidence: {best['confidence']}")

    if best["confidence"] < 0.5:
        st.warning("Low confidence: needs human review by a customs broker.")

    st.subheader("Duty calculation")
    st.json(calculate_duty(value, best["duty_rate"], freight, insurance))

    st.subheader("Other candidates")
    st.table(results[1:])

st.caption("Not a substitute for a licensed customs broker.")