import streamlit as st
from utils.project_extractor import project_importance
from utils.project_extractor import extract_projects
from utils.similarity import project_similarity
from utils.pdf_reader import extract_text_from_pdf
from utils.similarity import compute_similarity, final_score
from utils.skill_matcher import extract_skills_semantic as extract_skills, skill_score
from utils.explainer import generate_explanation

st.markdown("## 🚀 AI Resume Screening System")

st.title("AI Resume Screening System")

jd = st.text_area("Enter Job Description")

uploaded_files = st.file_uploader(
    "Upload Resumes",
    accept_multiple_files=True
)

if st.button("Analyze"):

    if not jd :
        st.warning("Please Enter Job Description")
        st.stop()

    if not uploaded_files:
        st.warning("Please upload at least one resume")
        st.stop()
    
    with st.spinner("Analyzing resumes..."):
        
        resumes = []

        # STEP 1: extract text + name
        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            resumes.append((file.name, text))
        
        # STEP 2: JD skills
        jd = jd.lower()
        jd_skills = extract_skills(jd)
        
        if not jd_skills:
            jd_skills = ["java backend development", "api development"]
        
        # STEP 3: separate texts for similarity
        resume_texts = [text for _, text in resumes]
        similarity_scores = compute_similarity(jd, resume_texts)
        
        results = []
        
        # STEP 4: combine score
        for i, (name, resume) in enumerate(resumes):
            
            res_skills = extract_skills(resume)
            
            sim = similarity_scores[i]
            skill = skill_score(jd_skills, res_skills)
            project_text = extract_projects(resume)
            proj_score = project_similarity(jd, project_text)
            importance = project_importance(project_text)
            score = (0.5 * sim) + (0.2 * skill) + (0.2 * proj_score) + (0.1 * importance)
            
            results.append((name, score, res_skills))
        
        # STEP 5: sort
        results.sort(key=lambda x: x[1], reverse=True)
        
        # STEP 6: display
        for i, (name, score, skills) in enumerate(results):
            missing = list(set(jd_skills) - set(skills))
            explanation = generate_explanation(score,skills,missing)

            # 🎨 Color based on score
            if score > 0.7:
                color = "🟢"
            elif score > 0.5:
                color = "🟡"
            else:
                color = "🔴"

            st.markdown(f"""
            ### {color} Rank {i + 1} : {name})

            **Score:** {score:.2f}  
            **Matched Skills:** {', '.join(skills) if skills else 'None'}  
            **Missing Skills:** {', '.join(missing) if missing else 'None'}  
            💡 *{explanation}*
            """)
            st.write(f"Project Strength: {importance:.2f}")
    
            st.markdown("---")