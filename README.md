# 📝 Text Summarizer App

A Streamlit-based AI application that summarizes long pieces of text using Large Language Models (LLMs). The app leverages LangChain's Map-Reduce summarization chain and the Groq API to efficiently process and summarize lengthy documents.

## 🚀 Features

* Summarize long-form text instantly.
* Handles large inputs using text chunking.
* Uses LangChain's Map-Reduce summarization strategy.
* Powered by Groq-hosted LLMs.
* Simple and user-friendly Streamlit interface.
* Secure API key input through the UI.

---

## 🛠️ Tech Stack

* Python 3.11
* Streamlit
* LangChain
* LangChain OpenAI
* Groq API
* Recursive Character Text Splitter

---

## 📂 Project Structure

```text
003-App-To-Summarize-Text/
│
├── app.py
├── requirements.txt
├── pyproject.toml
├── .env
├── .gitignore
├── basic_schema.ipynb
├── README.md
│
└── assets/
    └── screenshots/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd 003-App-To-Summarize-Text
```

### 2. Create Virtual Environment

Using Poetry:

```bash
poetry install
```

Activate Environment:

```bash
poetry shell
```

### 3. Install Dependencies

```bash
poetry install
```

or

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

Note: The current application accepts the API key directly from the Streamlit interface, so the `.env` file is optional.

---

## ▶️ Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 📖 How It Works

1. User enters a Groq API key.
2. User pastes a large block of text.
3. LangChain splits the text into chunks.
4. The Map-Reduce summarization chain processes each chunk.
5. The LLM generates partial summaries.
6. LangChain combines them into a final concise summary.
7. The summary is displayed in the Streamlit interface.

---

## 🧠 Summarization Workflow

```text
Input Text
     │
     ▼
Text Splitter
     │
     ▼
Document Chunks
     │
     ▼
Map Phase (Summarize Chunks)
     │
     ▼
Reduce Phase (Combine Summaries)
     │
     ▼
Final Summary
```

---

## 📦 Dependencies

Main libraries used:

* streamlit
* langchain
* langchain-openai
* openai
* tiktoken

Install manually:

```bash
pip install streamlit langchain langchain-openai openai tiktoken
```

---

## 🔮 Future Improvements

* Upload PDF files.
* Upload DOCX documents.
* Adjustable summary length.
* Bullet-point summaries.
* Download summary as PDF.
* Multi-language support.
* Conversation memory for document analysis.

---

## 👨‍💻 Author

**Ayush Pandey**

AI & Full-Stack Developer

Portfolio:
https://portfolio-sandy-sigma-49.vercel.app/

---

## 📜 License

This project is open-source and available under the MIT License.
