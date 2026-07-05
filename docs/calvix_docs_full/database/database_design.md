# Calvix Database Design

## Main Tables

- users
- health_profiles
- foods
- diseases
- disease_food_rules
- recipes
- meal_plans
- daily_logs
- chat_history
- notifications
- medical_reports

## Current Implemented Tables

### users
Stores registered users.

Fields:
- id
- full_name
- email
- hashed_password
- is_active
- is_admin
- created_at
- updated_at

### health_profiles
Stores health information for each user.

Fields:
- id
- user_id
- age
- gender
- height_cm
- weight_kg
- bmi
- activity_level
- goal
- medical_conditions
- allergies
- food_preference

### foods
Stores food nutrition information.

Fields:
- id
- fdc_id
- name
- category
- calories
- protein
- carbohydrates
- fat
- fiber
- sugar
- sodium
- nutrients

## ER Diagram Text

```text
users 1 ---- 1 health_profiles
users 1 ---- many meal_plans
users 1 ---- many daily_logs
users 1 ---- many chat_history
foods many ---- many recipes
foods many ---- many disease_food_rules
```
