import datetime

def save_log(ai_score, similarity, suspicion):
    now = datetime.datetime.now()

    log_entry = f"""
Date: {now}
AI Score: {round(ai_score, 3)}
Handwriting Similarity: {round(similarity, 3)}
Suspicion Score: {round(suspicion, 3)}
----------------------------------------
"""

    with open("history.log", "a") as f:
        f.write(log_entry)

    print("✅ Log saved")
    print("Logging function called")