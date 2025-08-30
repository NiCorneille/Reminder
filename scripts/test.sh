# scripts/test.sh
#!/bin/bash
DB_USER="med_user"
DB_PASS="med_password123"
DB_NAME="medicaments_db"

echo "Test de la connexion à MariaDB..."
mysql -u$DB_USER -p$DB_PASS -e "USE $DB_NAME; SELECT 1;" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "Connexion réussie à $DB_NAME."
else
    echo "Échec de la connexion à $DB_NAME."
    exit 1
fi

echo "Test des tables..."
TABLES=$(mysql -u$DB_USER -p$DB_PASS -e "SHOW TABLES;" $DB_NAME | grep -v "Tables_in_" | wc -l)
if [ $TABLES -eq 5 ]; then
    echo "Toutes les tables sont présentes ($TABLES tables)."
else
    echo "Nombre de tables incorrect ($TABLES au lieu de 5)."
    exit 1
fi