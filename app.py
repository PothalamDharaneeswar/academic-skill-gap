# app.py

import streamlit as st
from agents import AcademicAgentSystem
from utils import format_output


st.set_page_config(page_title="Skill Gap Agent", layout="wide")

st.title("Academic Skill Gap Analysis Agent")
st.write("Multi-Agent LLM Academic Advisor System")


current_syllabus = st.text_area(
    "Enter Current Semester Syllabus",
    height=200
)

future_syllabus = st.text_area(
    "Enter Future Semester Syllabus",
    height=200
)


if st.button("Run Skill Gap Analysis"):

    if current_syllabus and future_syllabus:

        agent = AcademicAgentSystem()

        with st.spinner("Agents analyzing syllabus..."):

            result = agent.run_full_analysis(
                current_syllabus,
                future_syllabus
            )

            formatted = format_output(result)

        st.success("Analysis Complete")

        st.text_area(
            "Result",
            formatted,
            height=500
        )

    else:

        st.warning("Please enter both syllabus")
