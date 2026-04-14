def extract_projects(text):
    text = text.lower()
    
    keywords = ["project", "projects", "experience", "work"]
    
    for keyword in keywords:
        if keyword in text:
            # simple extraction (keyword ke baad ka text)
            start = text.find(keyword)
            return text[start:start+500]  # approx project section
    
    return ""
def project_importance(project_text):
    project_text = project_text.lower()

    strong_keywords = [
        "api", "backend", "machine learning", "ai", "model",
        "database", "system", "deployment", "cloud"
    ]

    medium_keywords = [
        "web", "app", "frontend", "dashboard"
    ]

    score = 0

    for word in strong_keywords:
        if word in project_text:
            score += 2

    for word in medium_keywords:
        if word in project_text:
            score += 1

    # normalize
    return min(score / 10, 1)