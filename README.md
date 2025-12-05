# Projet Data Filter  
_Un outil modulaire de chargement, filtrage et tri de données, compatible CSV, JSON, XML et YAML._

---

## Sommaire

1. Description du projet  
2. Fonctionnalités  
3. Architecture du projet  
4. Installation

---

## Description du projet

**Data Filter** est une application Python permettant :  
- De **charger des données** depuis différents formats (CSV, JSON, XML, YAML),  
- De **convertir des fichiers** depuis et vers différents formats (CSV, JSON, XML, YAML)
- D’appliquer des **filtres** personnalisés,
- D'exporter les données modifiés

---

## Fonctionnalités

- Lecture de fichiers **CSV / JSON / XML / YAML**  
- Filtrage conditionnel de données
- **API** (local) **AOP** (`api_io.py`)
- **Échantillons** de tests **fournis**  
- Interface Graphique Utilisateur **élégante**, **rafiné** et **intuitive**

---

## Architecture du projet

```plaintext
Projet-data-filter/
│
├── app/                        # GUI
│   ├── Archive/
│   │   └── appAR.py
│   │
│   ├── pages/
│   │   ├── __init__.py
│   │   ├── page_conversions.py
│   │   ├── page_donnees.py
│   │   ├── page_graphiques.py
│   │   └── page_statistiques.py
│   │
│   ├── app_state.py
│   └── main.py                 # Main
│
├── data_io/
│   ├── io/                     # In & Out Fichiers
│   │   ├── __init__.py
│   │   ├── csv_io.py
│   │   ├── json_io.py
│   │   ├── utils_io.py
│   │   ├── xml_io.py
│   │   └── yaml_io.py
│   │
│   ├── mp/                     # Manipulation des données
│   │   ├── __init__.py
│   │   ├── data_filter.py
│   │   └── data_sort.py
│   │
│   └── api_io.py
│
├── data_sample/                # Echantillons de données pour test
│   ├── input/
│   │   ├── csv/
│   │   ├── json/
│   │   ├── xml/
│   │   └── yaml/
│   │
│   ├── output/
│   │   ├── csv/
│   │   ├── json/
│   │   ├── xml/
│   │   └── yaml/
│
├── PROGRESSION.md
├── README.md           # <-- VOUS ETES ICI
└── requirements.txt
```

---

## Installation & Lancement

### Cloner le dépôt

```bash
git clone https://github.com/<votre-utilisateur>/Projet-data-filter.git
cd Projet-data-filter
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

### Lancement

```bash
python -m app.main
```

---



