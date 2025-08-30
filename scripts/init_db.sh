# scripts/init_db.sh
#!/bin/bash
DB_USER="med_user"
DB_PASS="med_password123"
DB_NAME="medicaments_db"

echo "Initialisation de la base de données $DB_NAME..."
mysql -u$DB_USER -p$DB_PASS -e "CREATE DATABASE IF NOT EXISTS $DB_NAME;"
mysql -u$DB_USER -p$DB_PASS $DB_NAME < sql/init.sql
if [ $? -eq 0 ]; then
echo "Base de données initialisée avec succès."
else
echo "Erreur lors de l'initialisation de la base de données."
exit 1
fi