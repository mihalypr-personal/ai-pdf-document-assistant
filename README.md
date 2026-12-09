# 📄 AI Document Q&A Assistant

A lightweight, Python-based document analysis web application that allows users to upload any PDF file and ask questions strictly grounded in its content. Built with **Streamlit**, **PyPDF**, and the **Google Gemini API**.

## ✨ Features

- **Dynamic PDF Upload:** Upload any PDF document directly through the browser interface.
- **Context-Grounded Answers (Anti-Hallucination):** Uses strict system prompting rules so the model answers *only* from the provided document and explicitly states when information is missing.
- **Multilingual Support:** Automatically responds in the same language as the user's question (e.g., English or Hungarian).
- **Text Extraction Caching:** Uses Streamlit's `@st.cache_data` to avoid re-parsing the same PDF on consecutive queries.
- **Secure API Key Handling:** Never stores credentials in source code; API keys are entered securely via a masked sidebar input at runtime.

## 🛠️ Tech Stack

- **Language:** Python 3
- **UI Framework:** Streamlit
- **LLM Integration:** Google GenAI SDK (`gemini-3.5-flash-lite`)
- **PDF Processing:** `pypdf`

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com
cd ai-pdf-document-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
streamlit run app.py
```

### 4. Usage
1. Obtain a free API key from [Google AI Studio](https://google.com).
2. Paste your API key into the left sidebar of the web interface.
3. Upload a PDF document and start asking questions.

## 🔮 Future Improvements

- Add chunking and vector search (embeddings) to support massive multi-hundred-page documents.
- Implement conversational memory (`st.session_state`) for multi-turn follow-up questions.
- Add automated evaluation tests (`pytest`) to verify grounding accuracy and negative test cases.
