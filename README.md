# 🔍 RAG Chat Application using LangChain + Groq + Streamlit

## 📌 Overview

This project is a **Retrieval-Augmented Generation (RAG)** application built using **LangChain**, **Groq LLM**, and **Streamlit**.

It allows users to:

* Ask questions about web-based content
* Retrieve relevant document chunks
* Generate accurate answers using an LLM

---

## 🚀 Features

* 🌐 Load data from a website using WebBaseLoader
* ✂️ Split text into chunks for efficient retrieval
* 🧠 Generate embeddings using Ollama
* 📦 Store vectors using FAISS
* 🔎 Retrieve relevant documents
* 🤖 Answer questions using Groq LLM (Mixtral model)
* 📊 Display document similarity results

---

## 🛠️ Tech Stack

* Python
* LangChain
* Groq (LLM API)
* Streamlit
* FAISS (Vector Store)
* Ollama Embeddings

---

## 📂 Project Structure

```
RAG_Project/
│── app.py
│── .env
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/rag-langchain-project.git
cd rag-langchain-project
```

### 2️⃣ Create Virtual Environment

```
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```
streamlit run app.py
```

---

## 💡 How It Works

1. Loads data from a website
2. Splits content into smaller chunks
3. Converts text into embeddings
4. Stores embeddings in FAISS
5. Retrieves relevant chunks based on query
6. Sends context + query to Groq LLM
7. Displays generated answer

---

## 📸 Output

* User enters a question
* App retrieves similar document chunks
* LLM generates a context-aware answer
* Relevant documents are displayed

---

## ⚠️ Notes

* Ensure Ollama is running for embeddings
* Do NOT upload `.env` file to GitHub
* API key is required for Groq

---

## 📌 Future Improvements

* Add PDF/document upload support
* Use multiple data sources
* Improve UI/UX
* Add chat history

---

## 👩‍💻 Author

Poornima Madubhashini

---

## ⭐ Contribute

Feel free to fork, improve, and submit PRs!
