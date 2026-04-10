def calculate_suspicion(ai_score, handwriting_score):
    # Convert similarity to risk
    handwriting_risk = 1 - handwriting_score

    # Weighted score
    suspicion = (
        ai_score * 0.6 +
        handwriting_risk * 0.4
    )

    return suspicion