# 🚀🤖 AI Resume Analyzer & Optimizer (LLM + NLP)
🔥 Smart AI System for Resume Analysis & ATS Optimization

---

## 🌟 Overview

An advanced AI-powered project that analyzes resumes against job descriptions, evaluates candidate-job fit, and provides intelligent suggestions to improve resumes using LLMs + NLP.

This system is designed to simulate real-world ATS (Applicant Tracking System) behavior and help candidates optimize their resumes for better job opportunities.

---

## 🎯 Key Features

### ✨ Resume Analysis
- Upload PDF resumes and analyze them against job descriptions

### ✨ AI Match Scoring
- Provides ATS-style match score based on resume-job similarity

### ✨ Skill Extraction
- Automatically extracts technical skills from resumes

### ✨ Missing Skills Detection
- Identifies important skills missing from the resume

### ✨ Strengths Identification
- Highlights strong areas in the resume

### ✨ Smart Suggestions
- Provides actionable improvements to increase selection chances

### ✨ 🚀 Resume Improver
- AI rewrites resume based on job description
- Makes it ATS-friendly and keyword optimized

### ✨ Interactive UI
- Built with Streamlit for real-time analysis

---

## 🧠 How It Works

- Resume is parsed from PDF using pdfplumber  
- NLP + embeddings compute semantic similarity  
- LLM analyzes resume vs job description  
- Extracts skills and identifies gaps  
- Generates:
  - Match Score  
  - Missing Skills  
  - Strengths  
  - Suggestions  
- Resume Improver rewrites content for better ATS performance  

---

## 🏗️ Project Structure
AI-Resume-Analyzer/
│── app.py # Streamlit UI
│── utils.py # AI + NLP logic
│── requirements.txt
│── README.md
│── .gitignore

---

## ⚙️ Installation

### 1️⃣ Clone Repository
git clone https://github.com/your-username/ai-resume-analyzer.git

cd ai-resume-analyzer

### 2️⃣ Install Dependencies
pip install -r requirements.txt

### 3️⃣ Add API Keys
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key

### 4️⃣ Run the Application
streamlit run app.py

---

## 📦 Requirements

- Python  
- Streamlit  
- pdfplumber  
- scikit-learn  
- sentence-transformers  
- google-generativeai  
- groq  

---

## 📊 Output Example

✔️ Semantic Similarity Score  
✔️ AI Match Score  
✔️ Extracted Skills  
✔️ Missing Skills  
✔️ Strengths & Suggestions  
✔️ Improved Resume Output  

---

## 🚀 Use Cases

🎯 Resume Optimization for Job Applications  
💼 ATS Simulation for Recruiters  
🧑‍💻 AI-based Career Tools  
📊 Skill Gap Analysis  
🎓 Academic AI/ML Projects  

---

## ⚠️ Notes

⚠️ Works best with detailed job descriptions  
⚠️ Short inputs may give less accurate results  
⚠️ API-based system requires internet connection  

---

## 🔥 Future Improvements

🚀 Export improved resume as PDF  
📊 Detailed scoring breakdown (skills, experience)  
🌐 Deploy on cloud (Streamlit / AWS)  
📂 Multi-resume comparison  
🎯 Job recommendation system  

---

## 👨‍💻 Author

Rohit Patil  
🔗 GitHub: https://github.com/RohitPatil4511  

---

## ⭐ Support

If you like this project:  
👉 Give it a ⭐ on GitHub  
👉 Share with your friends  
🚀