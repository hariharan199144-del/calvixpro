"""Starter AI chat engine for Calvix.

This version is rule-based and safe. Later it can call an LLM API with RAG.
"""


def build_chat_response(question: str, user_profile: dict | None = None) -> dict:
    q = question.lower().strip()
    conditions = ""
    if user_profile:
        conditions = (user_profile.get("medical_conditions") or "").lower()

    if "diabetes" in conditions and "mango" in q:
        answer = (
            "Mango can raise blood sugar because it contains natural sugar. "
            "You may need portion control and should follow your doctor's or dietitian's advice."
        )
    elif "protein" in q:
        answer = "Good protein options include eggs, lentils, beans, paneer, curd, fish, chicken, tofu, and nuts depending on your preference."
    elif "weight loss" in q or "lose weight" in q:
        answer = "For weight loss, focus on high-fiber foods, adequate protein, controlled portions, regular activity, and limiting sugary drinks and fried foods."
    else:
        answer = "I can help with food choices, meal planning, calories, protein, and healthy cooking suggestions based on your Calvix profile."

    return {
        "answer": answer,
        "safety_note": "Calvix provides nutrition support only and does not replace professional medical advice."
    }
