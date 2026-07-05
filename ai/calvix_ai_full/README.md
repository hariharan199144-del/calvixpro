# Calvix AI Folder

This folder contains the AI logic layer for Calvix: recommendation engine, meal planning, nutrition scoring, health safety guardrails, prompt templates, and simple evaluation tests.

## Folder structure

```text
ai/
├── engines/
│   ├── recommendation_engine.py
│   ├── meal_planner.py
│   ├── nutrition_score.py
│   ├── calorie_calculator.py
│   └── chat_engine.py
├── prompts/
│   ├── system_prompt.txt
│   ├── diet_plan_prompt.txt
│   └── safety_prompt.txt
├── rules/
│   ├── disease_food_rules.json
│   ├── allergy_rules.json
│   └── goal_rules.json
├── knowledge_base/
│   ├── nutrition_guidelines.md
│   └── safety_disclaimer.md
├── evaluation/
│   └── ai_test_cases.json
├── utils/
│   └── text_cleaner.py
├── notebooks/
│   └── README.md
└── tests/
    └── test_recommendation_engine.py
```

## How this AI layer works

1. The backend sends user health profile data to the AI engine.
2. The recommendation engine checks health goals, allergies, diseases, and food preference.
3. The meal planner creates breakfast, lunch, dinner, and snack suggestions.
4. The chat engine creates safe responses for nutrition-related questions.
5. Safety rules prevent the app from acting as a doctor or giving dangerous advice.

## Important safety rule

Calvix gives nutrition guidance only. It must not diagnose disease, replace doctors, prescribe medication, or recommend stopping medication.
