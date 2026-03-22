import streamlit as st

# Title of the app
st.set_page_config(page_title="SCERT Kerala Results 2026", page_icon="📝")

st.title("🔍 Check Your Plus One Result")
st.subheader("Official SCERT Kerala Portal")

# Input field for name
name = st.text_input("Enter Student Name:")

if name:
    st.write(f"Searching results for: **{name}**...")
    
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Download Result"):
            st.error("Error: Database connection lost. Try again!")

    with col2:
        # The prank button that moves (simulated)
        if st.button("Click to reveal score"):
            st.balloons()
            st.success("Result: 100% PURE VIBE! 😂")
            st.warning("Pranked! There are no results here yet.")

st.info("Madrid has a high probability of winning this season.")
