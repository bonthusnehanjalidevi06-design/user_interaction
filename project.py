import streamlit as st
import pandas as pd
import numpy as np

# Set page configuration layout
st.set_page_config(page_title="Analytics Dashboard", layout="wide")

st.title("📊 Custom Metric & Session Tracker")
st.write("Interact with the controls below to see how Streamlit dynamically updates metrics.")

# Initialize global session state values so they persist when buttons are clicked
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# Sidebar controls
st.sidebar.header("Configuration Options")
user_name = st.sidebar.text_input("Enter Your Name", value="Developer")
chart_rows = st.sidebar.slider("Number of Random Data Points", min_value=10, max_value=100, value=50)

# Main layout split into two columns
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"Welcome back, {user_name}!")
    
    # Trigger an increment action that updates session memory
    if st.button("Increment Session Counter"):
        st.session_state.counter += 1
        
    st.metric(label="Total Continuous Clicks", value=st.session_state.counter)

with col2:
    st.subheader("Real-Time Analytics Generation")
    
    # Generate random data points based on user slider input
    random_data = pd.DataFrame(
        np.random.randn(chart_rows, 2),
        columns=['Metric A', 'Metric B']
    )
    
    # Render an interactive line chart directly inside the web browser
    st.line_chart(random_data)

st.success("Application state compiled cleanly from top to bottom!")