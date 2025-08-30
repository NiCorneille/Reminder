# scripts/start_flask.sh
#!/bin/bash
echo "Activation de l'environnement virtuel..."
source .venv/Scripts/activate

echo "Installation des dépendances..."
pip install -r requirements.txt

echo "Lancement de Flask..."
python run.py