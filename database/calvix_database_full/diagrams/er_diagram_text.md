# Calvix ER Diagram Text

users 1 ── 1 health_profiles
users 1 ── many meal_plans
users 1 ── many daily_logs
users 1 ── many ai_conversations
users 1 ── many medical_reports
users 1 ── many notifications

diseases 1 ── many disease_food_rules

foods are used by recommendation logic, food search, meal planning, and USDA import.
recipes are used by meal planning and recipe recommendation.
