# 🔐 MyPass - Gestionnaire de mots de passe

Application de bureau en Python (Tkinter) pour générer et enregistrer des mots de passe.

## Fonctionnalités

- Saisie du site, de l'email / nom d'utilisateur et du mot de passe
- Génération d'un mot de passe aléatoire de 16 caractères (lettres, chiffres, symboles)
- Copie automatique du mot de passe généré dans le presse-papiers
- Confirmation avant l'enregistrement
- Sauvegarde dans un fichier `data.json`
- Logo personnalisable (cadenas dessiné par défaut)

## Prérequis

- Python 3.9 ou plus récent
- Tkinter (inclus avec Python sur Windows et macOS)
- [Pillow](https://pypi.org/project/pillow/) (optionnel, pour afficher le logo)

```bash
python -m pip install pillow
```

## Lancer l'application

```bash
python main.py
```

## Structure du projet

```
.
├── main.py       # Application
├── logo.png      # Logo (optionnel, redimensionné en 200x200)
├── data.json     # Données enregistrées (créé automatiquement)
└── README.md
```

## Utilisation

1. Entre le nom du site.
2. Vérifie ou modifie l'email (pré-rempli, modifiable via `DEFAULT_EMAIL` dans `main.py`).
3. Clique sur **Generate Password** pour générer un mot de passe, ou tape le tien.
4. Clique sur **Add** puis confirme.

Format de `data.json` :

```json
{
    "example.com": {
        "email": "momo@email.com",
        "password": "aB3$kL9!xY2#mQ7&"
    }
}
```

## Sécurité

⚠️ Les mots de passe sont stockés **en clair** dans `data.json`. Ce projet est un exercice d'apprentissage : ne l'utilise pas pour tes vrais comptes sans ajouter de chiffrement (par exemple avec `cryptography.fernet`).

Ajoute `data.json` à ton `.gitignore` pour ne pas le publier :

```
data.json
```

## Améliorations possibles

- [ ] Bouton **Search** pour retrouver un mot de passe
- [ ] Chiffrement des données
- [ ] Mot de passe maître au lancement

## Technologies

- Python
- Tkinter
- Pillow
