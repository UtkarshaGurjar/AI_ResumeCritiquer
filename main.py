import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI

st.set_page_config(page_title="AI Resume Critiquer", page_icon="📝", layout="centered")
st.title("AI Resume Critiquer")
st.markdown("Upload your resume and get AI-rendered feedback on how to improve it.")    

uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf","txt"])
job_role = st.text_input("Enter the job role you're applying for (optional)")

analyze = st.button("Analyze Resume")

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(txt_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return txt_file.read().decode("utf-8")

if analyze and uploaded_file:
    try: 
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("The uploaded file is empty.")
            st.stop()

        prompt = f"""Please critique the following resume and provide constructive feedback.
        Focus on following aspects:
        1. Overall structure and format
        2. Key sections (Education, Work Experience, Skills, Projects, etc.)
        3. Experience descriptions
        4. Overall content and relevance to the job role
        5. Suggestions for improvement for {job_role if job_role else 'general job application'}

        Resume content:
        {file_content}

        Please provide your analysis in a clear, structured format with specific recommendation"""

        client = OpenAI(api_key="anything", base_url="http://0.0.0.0:4000 ")

        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.7
        )
        st.markdown("### Analysis Results")
        st.markdown(response.choices[0].message.content)

    except Exception as e:
        st.error(f"An error occurred during analysis: str{e}")
        st.stop()
