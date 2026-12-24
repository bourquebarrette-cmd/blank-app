import streamlit as st

st.set_page_config(
    page_title="WealthPilot AI",
    page_icon="📈"
)

st.title("📈 WealthPilot AI")
st.subheader("Ton assistant intelligent d'investissement")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choisir un module",
    ["Dashboard", "Day Trading", "Swing Trading"]
)

if page == "Dashboard":
    st.header("Mon portefeuille")

    capital = st.number_input(
        "Capital expérimental CAD",
        min_value=20,
        max_value=100,
        value=20,
        step=5
    )

    col1, col2 = st.columns(2)

    col1.metric("Capital disponible", f"{capital} $")
    col2.metric("Moteurs", "2")

    st.divider()

    st.subheader("Mes stratégies")

    st.info("⚡ Day Trading : simulation uniquement")
    st.success("📊 Swing Trading : analyse")

    st.subheader("Liste de surveillance")

    st.write("NVDA | AAPL | MSFT | VFV.TO | XEQT.TO")

elif page == "Day Trading":
    st.header("⚡ Day Trading")
    st.info("Moteur en construction")

elif page == "Swing Trading":
    st.header("📊 Swing Trading")
    st.info("Moteur en construction")

st.divider()
st.caption("WealthPilot AI | MVP V1.0 | Mode DEMO")
