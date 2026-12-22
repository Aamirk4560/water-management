import matplotlib.pyplot as plt
import streamlit as st

from analysis import USE, build_prompt, load, meter_summary, monthly_use, network_figure
from llm import LLMError, ask

SAMPLE_FILE = "data/water.xlsx"

st.set_page_config(page_title="Water Management", page_icon="💧", layout="wide")
st.title("💧 Water Management")
st.write("Explore water meter readings, find meters with unstable use, and get suggestions.")

uploaded = st.sidebar.file_uploader("Upload an Excel file", type="xlsx")
st.sidebar.caption("Without a file, the app uses the sample dataset.")
try:
    data = load(uploaded or SAMPLE_FILE)
except ValueError as error:
    st.error(str(error))
    st.stop()

st.subheader("Meters")
summary = meter_summary(data)
st.dataframe(summary.style.format({"Average": "{:.1f}", "Variation": "{:.0%}"}, na_rep="n/a"))
st.caption("Consumption in HCF (hundred cubic feet). A higher variation means less stable use.")

left, right = st.columns(2)
with left:
    st.subheader("Supply network")
    figure = network_figure(data)
    st.pyplot(figure)
    plt.close(figure)
with right:
    st.subheader("Monthly use")
    meter = st.selectbox("Meter", summary.index)
    use = monthly_use(data, meter)
    st.bar_chart(use, y_label=USE)

if st.button("Suggest improvements", type="primary"):
    try:
        with st.spinner("Writing suggestions..."):
            st.markdown(ask(build_prompt(meter, use)))
    except LLMError as error:
        st.error(str(error))
