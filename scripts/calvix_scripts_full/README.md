# Calvix Scripts Folder

This folder contains helper scripts for local development, database setup, data import, backups, deployment preparation, and maintenance.

## Folder Structure

```text
scripts/
├── database/
│   ├── init_db.ps1
│   ├── init_db.sh
│   ├── check_db_connection.ps1
│   └── reset_local_db_warning.sql
├── data/
│   ├── import_usda_foods.ps1
│   ├── import_usda_foods.sh
│   └── clean_food_data.py
├── dev/
│   ├── run_backend.ps1
│   ├── run_frontend.ps1
│   ├── run_full_stack.ps1
│   └── install_backend_dependencies.ps1
├── backup/
│   ├── backup_db.ps1
│   └── restore_db.ps1
├── deployment/
│   ├── railway_start_command.txt
│   ├── render_start_command.txt
│   └── production_env_check.py
├── maintenance/
│   ├── clear_pycache.ps1
│   └── health_check.py
└── utils/
    └── generate_secret_key.py
```

## How to Use

Copy this folder into your main Calvix project root:

```text
calvix/
├── backend/
├── frontend/
├── database/
├── ai/
├── docs/
├── deployment/
└── scripts/
```

Most PowerShell scripts should be run from the project root unless mentioned otherwise.

Example:

```powershell
.\scripts\dev\run_backend.ps1
```

## Important Notes

- Do not commit real `.env` passwords or API keys to GitHub.
- Review reset scripts before running them.
- Use backup scripts before making major database changes.
