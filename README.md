# 🚀 CodeGuru - AI Coding Assistant

CodeGuru is an AI-powered coding assistant built using Python, Gradio, and Ollama.  
It can generate coding responses locally using an AI model without relying on paid cloud APIs.

---

## 📌 Features

✅ AI-powered coding assistant  
✅ Real-time response generation  
✅ Runs locally using Ollama  
✅ Simple and interactive UI with Gradio  
✅ Lightweight and beginner-friendly project  

---

## 🛠️ Technologies Used

- Python
- Gradio
- Ollama
- Qwen2.5-Coder Model
- Requests Library

---

## 📷 Project Demo

The user enters a coding prompt and the AI generates a response in real time.

Example:
- Python code for prime number
- Factorial program
- SQL queries
- Sorting algorithms

---

## ⚙️ How It Works

1. User enters a coding prompt
2. Python sends request to Ollama API
3. AI model processes the request
4. Response is streamed back in real time
5. Output is displayed using Gradio interface

---

## 📂 Project Structure

```bash
CodeGuru/
│
├── app.py
├── requirements.txt
├── modelfile
├── README.md
└── .gitignore
```

---

## ▶️ Run Locally

### Step 1: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 2: Run Ollama Model

```bash
ollama run qwen2.5-coder:1.5b
```

### Step 3: Run Application

```bash
python app.py
```

---

## 💡 Future Improvements

- Chat history support
- Multiple AI model support
- Voice input support
- Dark mode UI
- Syntax highlighting

---

## 👨‍💻 Developer

Developed by Devesh Kumar
