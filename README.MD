# 📚 ResearchAI – Research Paper Summarizer

ResearchAI is a simple AI-powered web application built using **Streamlit** and **LangChain** that generates summaries of research papers based on the user's preferred explanation style and length.

## ✨ Features

- Select from a collection of popular research papers.
- Choose an explanation style:
  - Beginner-Friendly
  - Technical
  - Code-Oriented
  - Mathematical
- Customize the summary length.
- Generate summaries using Google's Gemini model.

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API

## 🚀 Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/preranabothra9-afk/Research_tool.git
   cd Research_tool
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv myenv
   myenv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Gemini API key:

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

5. Run the application:

   ```bash
   streamlit run app.py
   ```
