# Update these values before running
$DB_NAME = "calvix_db"
$DB_USER = "postgres"
$BACKUP_DIR = ".\backups"

if (!(Test-Path $BACKUP_DIR)) {
    New-Item -ItemType Directory -Path $BACKUP_DIR
}

$DATE = Get-Date -Format "yyyyMMdd_HHmmss"
$OUT_FILE = "$BACKUP_DIR\calvix_db_$DATE.sql"

pg_dump -U $DB_USER -d $DB_NAME -f $OUT_FILE
Write-Host "Backup saved to $OUT_FILE"
