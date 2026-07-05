import google.generativeai as genai


def generate_explanation(api_key, user, foods, recipes):

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.0-flash")

    prompt = f"""
You are Calvix AI Nutrition Assistant.

Explain the food recommendation in simple language.

User details:
{user}

Recommended foods:
{foods}

Recommended recipes:
{recipes}

Give output in this format:

1. Why these foods are recommended
2. Why these recipes are suitable
3. Foods to avoid
4. Simple one-day diet plan
5. Safety note
"""

    response = model.generate_content(prompt)

    return response.text