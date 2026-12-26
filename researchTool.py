from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate

load_dotenv()

st.set_page_config(
    page_title='Research AI',
    page_icon="📚",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1000px;
    }

    .hero {
        text-align: center;
        padding: 30px 10px;
    }

    .hero h1 {
        font-size: 42px;
        font-weight: 700;
        color: #000000;
    }

    .hero p {
        color: #a0aec0;
        font-size: 17px;
    }

    .stButton > button {
        width: 100%;
        border-radius: 10px;
        height: 48px;
        background-color: #6366f1;
        color: white;
        font-weight: 600;
        border: none;
    }

    .stButton > button:hover {
        background-color: #4f46e5;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

model = ChatGoogleGenerativeAI(model='gemini-helium')

# Header
st.markdown("""
<div class="hero">
    <h1>📚 ResearchAI</h1>
    <p>Understand complex research papers, simplified.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.subheader("Configure your research")

col1, col2 = st.columns(2)

# inputs to be taken from user
with col1:
    paper_input = st.selectbox("Select Research paper name",["Attention is All You Need","BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])

    style_input = st.selectbox("Select Explanation Style", ["Beginner-Friendly", "Technical", "Code- Oriented", "Mathematical"])

with col2:
    length_input = st.selectbox("Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"])

template = PromptTemplate(
    template="""
    Please summarize the research paper titled "{paper_input}" with the following specifications:
    Explanation Style: {style_input}
    Explanation Length: {length_input}
    1. Mathematical Details:
    - Include relevant mathematical equations if present in the paper.
    I - Explain the mathematical concepts using simple, intuitive code snippets where
    applicable.
    2. Analogies:
    - Use relatable analogies to simplify complex ideas.
    If certain information is not available in the paper, respond with: "Insufficient
    information available" instead of guessing.
    Ensure the summary is clear, accurate, and aligned with the provided style and length. 
""",
    input_variables=['paper_input', 'style_input', 'length_input']
)

# filling placeholders
prompt = template.invoke({
    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input
})

if st.button("✨ Generate Research Summary"):
    
    result = model.invoke(prompt)
    st.write(result)