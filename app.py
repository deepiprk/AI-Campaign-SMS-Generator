import streamlit as st

st.set_page_config(
    page_title="AI Campaign SMS Generator",
    page_icon="📩",
    layout="wide"
)

st.title("📩 AI Campaign SMS Generator")

st.markdown("""
Generate compliant SMS templates for banking campaigns using AI Agents.
""")

st.divider()

# Sidebar
st.sidebar.title("Campaign Configuration")

product = st.sidebar.selectbox(
    "Select Product",
    [
        "Card Collections",
        "Retail Asset Collections",
        "Home Loan Collections",
        "CBC Collections"
    ]
)

persona = st.sidebar.selectbox(
    "Customer Persona",
    [
        "Salaried Professional",
        "Self Employed",
        "Senior Citizen",
        "Young Professional",
        "Chronic Defaulter"
    ]
)

tone = st.sidebar.radio(
    "Tone",
    [
        "Soft Reminder",
        "Firm Reminder",
        "Strong Reminder"
    ]
)

objective = st.sidebar.text_area(
    "Campaign Objective"
)

reference_sms = st.sidebar.text_area(
    "Reference SMS (Optional)"
)

generate = st.sidebar.button("🚀 Generate SMS")

st.subheader("Generated Templates")

if not generate:
    st.info("Configure the campaign and click 'Generate SMS'.")