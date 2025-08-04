import streamlit as st

with open ("FULL_STACK_GUIDE_FOR_BEGINNERS.md", "r", encoding="utf-8") as f:
    md_content = f.read()


st.markdown(md_content, unsafe_allow_html=True)