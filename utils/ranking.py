def rank_resumes(resumes, scores):
    ranked = list(zip(resumes, scores))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked