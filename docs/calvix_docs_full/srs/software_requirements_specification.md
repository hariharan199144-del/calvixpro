# Software Requirements Specification - Calvix

## 1. Introduction

Calvix is an AI-powered Nutrition and Health Assistant web application that helps users receive personalized food recommendations, diet plans, meal suggestions, nutrition insights, and health monitoring support based on their health profile.

Calvix provides nutrition decision support only. It does not diagnose, treat, or replace medical professionals.

## 2. Scope

The system includes user authentication, health profile management, food and nutrition search, USDA data integration, disease-based food rules, AI recommendations, meal planning, progress tracking, AI chat, and admin tools.

## 3. Users

- Guest User
- Registered User
- Admin
- Future: Dietitian / Healthcare Professional

## 4. Functional Requirements

### Authentication
- User registration
- User login
- JWT authentication
- Protected routes
- Current user profile

### Health Profile
- Age, gender, height, weight
- BMI calculation
- Activity level
- Goal selection
- Medical conditions
- Allergies
- Food preferences

### Food & Nutrition
- Food search
- Nutrition details
- USDA food importer
- Food database storage

### AI Recommendation
- Personalized food suggestions
- Foods to eat
- Foods to avoid
- Goal-based recommendations
- Disease-aware suggestions

### Meal Planning
- Daily meal plan
- Weekly meal plan
- Calories and macronutrients

### AI Chat
- Nutrition Q&A
- Profile-aware responses
- Safety disclaimers

## 5. Non-Functional Requirements

- Secure password storage
- JWT-based authentication
- PostgreSQL database
- Responsive frontend
- API documentation
- Scalable modular backend
- Error handling
- Maintainable architecture

## 6. Constraints

- Health guidance must be evidence-based.
- AI responses must not claim medical diagnosis.
- User health data must be protected.
