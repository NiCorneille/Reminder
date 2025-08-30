// app/static/js/scripts.js
document.addEventListener('DOMContentLoaded', function () {
    // Charger les médicaments pour le tableau de bord
    if (document.getElementById('medication-list')) {
        fetch('/api/medications')
            .then(response => {
                if (!response.ok) {
                    throw new Error('Erreur lors du chargement des médicaments');
                }
                return response.json();
            })
            .then(data => {
                const medicationList = document.getElementById('medication-list');
                if (data.length === 0) {
                    medicationList.innerHTML = '<li>Aucun médicament ajouté.</li>';
                } else {
                    data.forEach(med => {
                        const li = document.createElement('li');
                        li.textContent = `${med.name} - Dosage: ${med.dosage}, Fréquence: ${med.frequency}`;
                        medicationList.appendChild(li);
                    });
                }
            })
            .catch(error => {
                console.error('Erreur:', error);
                document.getElementById('medication-list').innerHTML = '<li>Erreur lors du chargement des médicaments.</li>';
            });
    }

    // Validation simple des formulaires
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function (e) {
            const inputs = form.querySelectorAll('input[required], textarea[required]');
            let valid = true;
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    valid = false;
                    input.style.borderColor = 'red';
                } else {
                    input.style.borderColor = '';
                }
            });
            if (!valid) {
                e.preventDefault();
                alert('Veuillez remplir tous les champs obligatoires.');
            }
        });
    });
});