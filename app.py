import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

genai.configure(api_key="YOUR_API_KEY_HERE")

model = genai.GenerativeModel("gemini-2.5-flash")


def extract_text(pdf_file):
    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


st.title("AI Resume Reviewer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    resume_text = extract_text(uploaded_file)

    prompt = f"""
    You are an expert HR recruiter.

    Analyze this resume and provide:

    1. Professional Summary
    2. Strengths
    3. Weaknesses
    4. Missing Skills
    5. ATS Score
    6. Improvement Suggestions

    Resume:

    {resume_text}
    """

    response = model.generate_content(prompt)

    st.write(response.text)