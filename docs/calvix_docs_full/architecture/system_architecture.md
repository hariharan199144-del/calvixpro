# Calvix System Architecture

## High-Level Architecture

```text
User Browser
   |
   v
React Frontend
   |
   v
FastAPI Backend
   |
   +--> PostgreSQL Database
   +--> USDA FoodData Central API
   +--> AI Recommendation Engine
   +--> Future LLM / OCR / Vision APIs
```

## Backend Modules

- Authentication
- User Management
- Health Profile
- Food Database
- USDA Importer
- Recommendation Engine
- Meal Planner
- AI Chat
- Progress Tracking
- Admin

## Data Flow

```text
User Input -> API Validation -> Service Layer -> Database / AI Engine -> Response -> Frontend
```

## Security Flow

```text
Login -> Verify Password -> Generate JWT -> User sends JWT -> Backend validates token -> Protected API access
```
