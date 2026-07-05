-- Basic starter rules for MVP. Expand using trusted medical/nutrition guidelines.
INSERT INTO disease_food_rules (disease_id, food_name, rule_type, reason)
SELECT id, 'oats', 'recommended', 'High fiber food that can support better blood sugar control' FROM diseases WHERE name='diabetes'
UNION ALL
SELECT id, 'sugary drinks', 'avoid', 'High sugar drinks can rapidly increase blood glucose' FROM diseases WHERE name='diabetes'
UNION ALL
SELECT id, 'leafy vegetables', 'recommended', 'Low calorie, high micronutrient food' FROM diseases WHERE name='obesity'
UNION ALL
SELECT id, 'deep fried foods', 'avoid', 'High calorie and unhealthy fat content' FROM diseases WHERE name='obesity'
UNION ALL
SELECT id, 'banana', 'moderate', 'Contains potassium and carbohydrates; portion control may be needed' FROM diseases WHERE name='diabetes';
