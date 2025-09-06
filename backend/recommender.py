from ai_career_guidance.utils.scoring import pad_vector, cosine_score

def recommend(user_profile, careers):
    """Recommend careers for a user profile based on cosine similarity"""
    results = []
    for career in careers:
        # Convert dicts into vectors for comparison
        score = cosine_score(
            pad_vector(user_profile.keys(), user_profile),
            pad_vector(user_profile.keys(), career["skills"])
        )
        results.append({
            "name": career["name"],
            "score": round(score, 3)  # keep scores clean
        })
    # Return sorted recommendations
    return sorted(results, key=lambda x: x["score"], reverse=True)


def analyze_gaps(user_profile, career_profile):
    """Find skills where user is weaker than the career requires"""
    gaps = {}
    for skill, req in career_profile.items():
        user_val = user_profile.get(skill, 0.0)
        if user_val < req:
            gaps[skill] = round(req - user_val, 2)
    return gaps
