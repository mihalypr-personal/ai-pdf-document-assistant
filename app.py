import streamlit as st
from pypdf import PdfReader
from google import genai

# 1. Page configuration
st.set_page_config(page_title="AI Document Assistant", page_icon="📄")
st.title("📄 AI Document Q&A Assistant")
st.markdown("Upload any PDF document and ask questions strictly grounded in its content.")

# 2. Sidebar: API key & File uploader
api_key = st.sidebar.text_input("Enter your Gemini API key:", type="password")
uploaded_file = st.sidebar.file_uploader("Upload a PDF file", type=["pdf"])

# 3. Extract text from the uploaded PDF (cached by file bytes)
@st.cache_data
def extract_pdf_text(file_bytes):
    from io import BytesIO
    reader = PdfReader(BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

if uploaded_file is not None:
    pdf_text = extract_pdf_text(uploaded_file.getvalue())
    st.sidebar.success(f"Loaded: {uploaded_file.name} ({len(pdf_text):,} chars)")

    # 4. Question input & response generation
    question = st.text_input("Ask a question about the document:")

    if st.button("Ask") and question:
        if not api_key:
            st.warning("Please enter your Gemini API key in the left sidebar first.")
        else:
            with st.spinner("Analyzing document..."):
                client = genai.Client(api_key=api_key)

                prompt = f"""
                ROLE:
                You are a precise research and technical analysis assistant.

                TASK:
                Answer the user's question STRICTLY based on the DOCUMENT provided below.

                RULES:
                1. Only state facts explicitly supported by the text.
                2. If the answer cannot be found in the document, state clearly: "The provided document does not contain information on this topic."
                3. Mention which section or part of the document the information comes from, if identifiable.
                4. Use clear, concise bullet points when listing multiple items.
                5. Respond in the same language as the user's question.

                DOCUMENT:
                {pdf_text}

                QUESTION:
                {question}
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )
                st.markdown("### Answer:")
                st.write(response.text)
else:
    st.info("👈 Please upload a PDF file in the left sidebar to get started.")
