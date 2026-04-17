import pdfplumber
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json
import re
from functools import lru_cache

# ------------------ API KEYS ------------------
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

from groq import Groq
groq_client = Groq(api_key=GROQ_API_KEY)

# ------------------ MODEL ------------------

@lru_cache()
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

embed_model = load_model()
gemini_model = genai.GenerativeModel("gemini-2.0-flash")

# ------------------ HELPERS ------------------

def truncate_text(text, max_chars=2000):
    return text[:max_chars]

def extract_json(text):
    try:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        pass

    return {
        "match_score": "N/A",
        "missing_skills": [],
        "strengths": [],
        "suggestions": ["Parsing failed"]
    }

# ------------------ PDF ------------------

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content
    return text

# ------------------ SIMILARITY ------------------

def get_similarity_score(resume_text, jd_text):
    try:
        emb1 = embed_model.encode([resume_text])
        emb2 = embed_model.encode([jd_text])
        score = cosine_similarity(emb1, emb2)[0][0]
        return round(score * 100, 2)
    except:
        return 0

# ------------------ GROQ ANALYSIS ------------------

def analyze_with_groq(resume, jd):
    prompt = f"""
    You are an expert ATS system.

    Analyze resume vs job description.

    Return STRICT JSON:
    {{
        "match_score": number (0-100),
        "missing_skills": [],
        "strengths": [],
        "suggestions": []
    }}

    Be realistic and extract technical keywords.

    Resume:
    {resume}

    Job Description:
    {jd}
    """

    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return extract_json(response.choices[0].message.content)

# ------------------ GEMINI (BACKUP) ------------------

def analyze_with_gemini(resume, jd):
    prompt = f"""
    Analyze resume vs job description and return JSON with:
    match_score, missing_skills, strengths, suggestions.

    Resume:
    {resume}

    Job Description:
    {jd}
    """

    response = gemini_model.generate_content(prompt)
    return extract_json(response.text)

# ------------------ MAIN ------------------

def analyze_resume(resume, jd):
    resume = truncate_text(resume)
    jd = truncate_text(jd)

    try:
        return analyze_with_groq(resume, jd)
    except Exception as e:
        print("Groq failed:", e)

    try:
        return analyze_with_gemini(resume, jd)
    except Exception as e:
        print("Gemini failed:", e)

    return {
        "match_score": "N/A",
        "missing_skills": [],
        "strengths": [],
        "suggestions": ["All APIs failed"]
    }

# ------------------ SKILLS ------------------

def extract_skills(resume):
    try:
        prompt = f"""
        Extract ALL technical skills from the resume.

        Return ONLY JSON:
        {{
            "skills": ["skill1", "skill2"]
        }}

        Resume:
        {resume}
        """

        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return extract_json(response.choices[0].message.content)

    except:
        return {"skills": []}

# ------------------ 🚀 RESUME IMPROVER ------------------

def improve_resume(resume, jd):
    prompt = f"""
    You are a professional resume writer.

    Improve the resume based on job description.

    Do:
    - Add missing keywords
    - Improve bullet points
    - Make ATS-friendly
    - Keep it concise

    Return improved resume in clean format.

    Resume:
    {resume}

    Job Description:
    {jd}
    """

    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content