import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY=AQ.Ab8RN6LbvdHLKr44z4NibxGqWjJpG1CY73FwnlsXrhAy1eDKEQ"))

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("Few-Shot Prompt Builder")

st.subheader("Add Examples")

ex1_in = st.text_input("Example 1 Input")
ex1_out = st.text_input("Example 1 Output")

ex2_in = st.text_input("Example 2 Input")
ex2_out = st.text_input("Example 2 Output")

st.subheader("Test Input")

user_input = st.text_area("Enter New Input")

if st.button("Generate"):

    prompt = f"""
Input: {ex1_in}
Output: {ex1_out}

Input: {ex2_in}
Output: {ex2_out}

Input: {user_input}
Output:
"""

    response = model.generate_content(prompt)

    st.write(response.text)
