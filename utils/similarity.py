from sentence_transformers import SentenceTransformer, util
import streamlit as st

@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

def compute_similarity(jd, resumes):
    all_texts = [jd] + resumes
    
    embeddings = model.encode(all_texts, convert_to_tensor=True)
    
    jd_embedding = embeddings[0]
    resume_embeddings = embeddings[1:]
    
    scores = util.cos_sim(jd_embedding, resume_embeddings)[0]
    
    return scores.tolist()


def final_score(similarity, skill_score, w1=0.85, w2=0.15):
    return (w1 * similarity) + (w2 * skill_score)

def project_similarity(jd, project_text):
    if not project_text:
        return 0
    
    jd_embedding = model.encode(jd, convert_to_tensor=True)
    proj_embedding = model.encode(project_text, convert_to_tensor=True)
    
    sim = util.cos_sim(jd_embedding, proj_embedding)
    
    return sim.item()