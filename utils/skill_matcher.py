from sentence_transformers import SentenceTransformer, util
import streamlit as st

# cache model
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

SKILLS = [
    "java backend development",
    "spring boot backend",
    "rest api development",
    "python programming",
    "machine learning",
    "deep learning",
    "data analysis",
    "sql database",
    "mongodb database",
    "frontend development",
    "react web development",
    "html css javascript",
]

# 🔥 precompute skill embeddings (IMPORTANT)
skill_embeddings = model.encode(SKILLS, convert_to_tensor=True)


def extract_skills_semantic(text):
    text_embedding = model.encode(text, convert_to_tensor=True)

    similarities = util.cos_sim(text_embedding, skill_embeddings)[0]

    matched_skills = []

    for i, score in enumerate(similarities):
        if score.item() > 0.35:
            matched_skills.append(SKILLS[i])

    return matched_skills[:5]  # always return list


def skill_score(jd_skills, resume_skills):
    if not jd_skills or not resume_skills:
        return 0

    matched = set(jd_skills) & set(resume_skills)
    return len(matched) / len(jd_skills)