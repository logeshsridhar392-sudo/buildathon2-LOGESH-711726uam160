
import streamlit as st

# --- Text ---
st.title("Big title")
st.header("Section")
st.write("Anything: text, numbers, lists, tables")
st.markdown("**bold** and *italic*")

# --- Inputs (each one returns the current value) ---
name   = st.text_input("Name")
age    = st.number_input("Age", min_value=0, max_value=120, value=18)
level  = st.slider("Level", 1, 10, 5)
dept   = st.selectbox("Department", ["CSE", "ECE", "MECH"])
choice = st.radio("Pick one", ["Yes", "No"])
agree  = st.checkbox("I agree")
when   = st.date_input("Date")

# --- Buttons ---
if st.button("Submit"):
    st.write("Clicked!")

# --- Messages ---
st.success("Done!")
st.error("Oops")
st.warning("Careful")
st.info("FYI")
st.balloons()          # 🎈 celebration

# --- Layout ---
col1, col2 = st.columns(2)
col1.metric("Score", 42)
with st.sidebar:
    st.write("Sidebar stuff")
tab1, tab2 = st.tabs(["Home", "Stats"])

# --- Data and charts ---
data = {"Subject": ["Maths", "Physics"], "Marks": [88, 76]}
st.table(data)
st.bar_chart(data, x="Subject", y="Marks")

# --- Remember values between reruns ---
if "score" not in st.session_state:
    st.session_state.score = 0
if st.button("+1"):
    st.session_state.score += 1
st.write("Score:", st.session_state.score)
