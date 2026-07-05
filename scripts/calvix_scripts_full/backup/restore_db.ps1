# Usage: .\restore_db.ps1 .\backups\calvix_db_YYYYMMDD_HHMMSS.sql
param(
    [Parameter(Mandatory=$true)]
    [string]$BackupFile
)

$DB_NAME = "calvix_db"
$DB_USER = "postgres"

psql -U $DB_USER -d $DB_NAME -f $BackupFile
Write-Host "Database restored from $BackupFile"
