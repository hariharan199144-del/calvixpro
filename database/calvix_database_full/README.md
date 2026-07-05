# Calvix Database Folder

This folder contains PostgreSQL database files for Calvix.

## Files

- `schema.sql` - Complete Calvix database schema.
- `seeds/seed_diseases.sql` - Starter disease data.
- `seeds/seed_food_rules.sql` - Starter disease-food rules.
- `scripts/check_tables.sql` - Shows all public tables.
- `scripts/reset_database.sql` - Deletes all Calvix tables. Use carefully.
- `diagrams/er_diagram_text.md` - Text ER diagram.

## How to use in pgAdmin

1. Open pgAdmin.
2. Open `calvix_db`.
3. Click `Tools -> Query Tool`.
4. Open `schema.sql` or paste its content.
5. Click Execute.
6. Then run seed files if needed.

## Recommended backend method

For your FastAPI backend, you can also use:

```powershell
python -m app.database.init_db
```

This creates tables from SQLAlchemy models.

Use this `database` folder mainly for backup, documentation, manual setup, and reference.
