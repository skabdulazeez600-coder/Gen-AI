# GenAI Content Transformer

A Streamlit application that uses Generative AI to transform uploaded PDF and TXT documents into summaries, quizzes, study notes and reports.

## Technologies Used

- Python
- Streamlit
- Gemini API
- Prompt Engineering
- PDF Processing

## Setup

1. Create and activate a Python virtual environment.
2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Features

- Upload PDF and TXT documents
- Generate summaries
- Generate quizzes
- Generate study notes
- Generate structured reports
- Download generated content as text files
