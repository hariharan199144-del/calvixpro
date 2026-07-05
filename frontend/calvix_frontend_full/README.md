# Calvix Frontend

React + Vite frontend for Calvix AI Nutrition & Health Assistant.

## Setup

```powershell
npm install
copy .env.example .env
npm run dev
```

Open:

```text
http://localhost:5173
```

Make sure the backend is running:

```text
http://127.0.0.1:8000
```

## Included screens

- Landing page
- Register
- Login
- Protected dashboard
- Health profile form
- Daily nutrition summary
- Food recommendations
- Food search
- Meal plan generator
- AI chat assistant

## Login flow

The frontend logs in through `/auth/login` using OAuth2 form data, stores the returned JWT token in localStorage, and sends it with protected API calls.
