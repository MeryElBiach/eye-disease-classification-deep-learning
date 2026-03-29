# 👁️ OphtAI — Analyse Intelligente de la Santé Oculaire

Application web permettant d'analyser des images de l'œil pour détecter d'éventuelles anomalies oculaires : **cataracte**, **glaucome**, **rétinopathie diabétique** ou **œil normal**.

> ⚠️ **Avertissement** : Cet outil est à but éducatif et informatif uniquement. Il ne remplace en aucun cas un diagnostic médical professionnel. Consultez toujours un ophtalmologue pour un avis médical.

---

## 🚀 Déploiement local

### Prérequis
- Python 3.9 ou supérieur
- pip

### Installation

```bash
# Cloner ou télécharger le projet
cd "projet deep learning"

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
streamlit run app.py
```

L'application sera accessible à l'adresse : `http://localhost:8501`

---

## ☁️ Déploiement sur Streamlit Cloud

1. **Poussez votre projet sur GitHub** (incluez `app.py`, `requirements.txt`, `resnet50_eye_disease_model.pth` et ce `README.md`).

2. Rendez-vous sur [share.streamlit.io](https://share.streamlit.io).

3. Connectez votre dépôt GitHub.

4. Configurez :
   - **Repository** : votre dépôt
   - **Branch** : `main`
   - **Main file path** : `app.py`

5. Cliquez sur **Deploy**.

> 💡 **Remarque** : Le fichier modèle (`resnet50_eye_disease_model.pth`) fait ~94 Mo. Assurez-vous que votre dépôt GitHub peut l'héberger (utilisez [Git LFS](https://git-lfs.github.com/) si nécessaire).

---

## 📁 Structure du projet

```
projet deep learning/
├── app.py                              # Application Streamlit
├── requirements.txt                    # Dépendances Python
├── resnet50_eye_disease_model.pth      # Modèle pré-entraîné
└── README.md                           # Ce fichier
```

---

## 🔍 Détails techniques

- **Architecture** : Réseau de neurones convolutif (Transfer Learning)
- **Classes détectées** : Cataracte, Glaucome, Rétinopathie diabétique, Œil normal
- **Format d'entrée** : Images de l'œil (JPEG, PNG)

---

## 📝 Licence

Projet académique — Semestre 4.
