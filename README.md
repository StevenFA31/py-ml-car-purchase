# ML Car Purchase Prediction

## Description
Ce projet utilise un **arbre de décision (DecisionTreeClassifier)** pour prédire si une personne achètera une voiture en fonction de son **genre, âge et salaire annuel**.  
Le projet inclut l’entraînement du modèle, la sauvegarde du modèle entraîné et la visualisation de l’arbre de décision.

---

## Contenu du repository

ml-car-purchase/
│
├─ data/
│   └─ car_data.csv           # Jeu de données
├─ main.py                    # Script principal pour entraîner et visualiser le modèle
├─ requirements.txt           # Dépendances Python
├─ car-purchase-decision.joblib  # Modèle entraîné
├─ car-purchase-decision.dot     # Fichier Graphviz de l'arbre
└─ car-purchase-decision.png     # Visualisation PNG de l'arbre



---

## Installation

1. Cloner le repository :
```bash
git clone <URL_DU_REPO>
cd ml-car-purchase
````

2. Créer et activer un environnement virtuel :

```bash
python3 -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows
```

3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

4. Installer Graphviz si nécessaire (pour générer le PNG) :

```bash
brew install graphviz   # Mac
sudo apt install graphviz  # Linux
```

---

## Utilisation

Exécuter le script principal :

```bash
python main.py
```

Le script va :

1. Charger le jeu de données `car_data.csv`
2. Prétraiter les données (conversion de `Gender` en numérique)
3. Entraîner l'arbre de décision
4. Sauvegarder le modèle (`.joblib`)
5. Générer le fichier Graphviz (`.dot`)
6. Générer la visualisation `.png` de l'arbre

---

## Auteurs

* Projet réalisé par **Steven FERREIRA ALVES** dans le cadre du cours de Data Science / Machine Learning à l’EPSI Toulouse.

---

## Licence

© 2023 Sylent. Tous droits réservés.
