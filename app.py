import streamlit as st

st.title("New Smart Student Planner")

subjects = st.slider(
    "Number of subjects", 1, 10, 5
)

hours = st.slider(
    "Daily study hours", 1, 8, 3
)

days = st.slider(
    "Days until exams", 1, 60, 15
)

total = hours * days

per_subject = total / subjects

st.metric("Total study hours", total)

st.metric(
    "Hours per subject",
    round(per_subject, 2)
)

st.success("Happy Learning!")
st.balloons()