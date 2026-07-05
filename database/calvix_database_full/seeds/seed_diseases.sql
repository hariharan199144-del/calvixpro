INSERT INTO diseases (name, description) VALUES
('diabetes', 'Blood sugar management nutrition support'),
('high_blood_pressure', 'Blood pressure friendly nutrition support'),
('high_cholesterol', 'Heart healthy cholesterol nutrition support'),
('obesity', 'Weight management nutrition support'),
('anemia', 'Iron and nutrient deficiency nutrition support')
ON CONFLICT (name) DO NOTHING;
