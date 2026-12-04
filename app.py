import streamlit as st
import os

from dotenv import load_dotenv
from google import genai

from utils.file_processor import extract_text


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found in .env file.")
    st.stop()

client = genai.Client(api_key=api_key)


def get_ai_response(prompt):

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        return "AI response failed: " + str(e)


def transform_content(text, option):

    text = text[:10000]

    if option == "summary":

        prompt = f"""
Create a simple summary of this document.

Give:
- Main topic
- Important points
- Key conclusion

Keep it short and easy to understand.

Document:
{text}
"""

    elif option == "quiz":

        prompt = f"""
Create 5 quiz questions from this document.

For every question:
1. Write the question.
2. Give four options.
3. Give the correct answer.

Document:
{text}
"""

    elif option == "notes":

        prompt = f"""
Create simple study notes from this document.

Use:
- Headings
- Bullet points
- Important definitions
- Important points

Make the notes easy for a college student to study.

Document:
{text}
"""

    else:

        prompt = f"""
Create a short structured report from this document.

Include:
Title
Introduction
Main Points
Important Findings
Conclusion

Use simple language.

Document:
{text}
"""

    return get_ai_response(prompt)


st.set_page_config(
    page_title="GenAI Content Transformer",
    page_icon="AI",
    layout="wide"
)


st.title("GenAI Content Transformer")

st.write(
    "Transform documents into summaries, quizzes, study notes and reports using Generative AI."
)

st.divider()

st.subheader("Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"]
)


if uploaded_file:

    text = extract_text(uploaded_file)

    if not text.strip():
        st.error("No readable text was found in this document.")
        st.stop()

    st.success("Document uploaded successfully.")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**File:**", uploaded_file.name)

    with col2:
        st.write("**Characters:**", len(text))

    st.divider()

    st.subheader("Choose an AI Transformation")

    col1, col2 = st.columns(2)

    with col1:

        summary_button = st.button(
            "Generate Summary",
            use_container_width=True
        )

        quiz_button = st.button(
            "Generate Quiz",
            use_container_width=True
        )

    with col2:

        notes_button = st.button(
            "Generate Study Notes",
            use_container_width=True
        )

        report_button = st.button(
            "Generate Report",
            use_container_width=True
        )


    if summary_button:

        with st.spinner("Generating summary..."):

            result = transform_content(
                text,
                "summary"
            )

        st.subheader("Generated Summary")

        st.write(result)

        st.download_button(
            "Download Summary",
            result,
            file_name="summary.txt",
            mime="text/plain"
        )


    if quiz_button:

        with st.spinner("Generating quiz..."):

            result = transform_content(
                text,
                "quiz"
            )

        st.subheader("Generated Quiz")

        st.write(result)

        st.download_button(
            "Download Quiz",
            result,
            file_name="quiz.txt",
            mime="text/plain"
        )


    if notes_button:

        with st.spinner("Generating study notes..."):

            result = transform_content(
                text,
                "notes"
            )

        st.subheader("Generated Study Notes")

        st.write(result)

        st.download_button(
            "Download Study Notes",
            result,
            file_name="study_notes.txt",
            mime="text/plain"
        )


    if report_button:

        with st.spinner("Generating report..."):

            result = transform_content(
                text,
                "report"
            )

        st.subheader("Generated Report")

        st.write(result)

        st.download_button(
            "Download Report",
            result,
            file_name="report.txt",
            mime="text/plain"
        )


    st.divider()

    st.subheader("Document Content")

    with st.expander("View Extracted Text"):

        st.text_area(
            "Extracted text",
            text,
            height=300
        )

else:

    st.info(
        "Upload a PDF or TXT file to start transforming your content."
    )
