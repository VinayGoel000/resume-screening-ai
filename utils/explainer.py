def generate_explanation(score, matched_skills, missing_skills):
    
    if score > 0.7:
        return f"Strong candidate with solid experience in {', '.join(matched_skills)}. Suitable for the role."
    
    elif score > 0.5:
        return f"Moderate fit. Has skills in {', '.join(matched_skills)} but lacks {', '.join(missing_skills)}."
    
    else:
        return f"Weak match. Missing critical skills like {', '.join(missing_skills)}."