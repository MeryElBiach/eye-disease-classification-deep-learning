import streamlit as st
import torch
import torch.nn as nn
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import os
import time

# ─────────────────────────────────────────────
# Configuration de la page
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="👁️ VisionAI Pro - Analyse Oculaire",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CSS MODERNE AVEC ANIMATIONS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ══════════════════════════════════════════════
   IMPORTS & VARIABLES
   ══════════════════════════════════════════════ */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

:root {
    --primary: #6366f1;
    --primary-dark: #4f46e5;
    --secondary: #06b6d4;
    --accent: #f43f5e;
    --success: #10b981;
    --warning: #f59e0b;
    --danger: #ef4444;
    --dark: #1e1b4b;
    --light: #f8fafc;
}

/* ══════════════════════════════════════════════
   GLOBAL STYLES
   ══════════════════════════════════════════════ */
html, body, [class*="st-"] {
    font-family: 'Poppins', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    min-height: 100vh;
}

/* Hide Streamlit defaults */
#MainMenu, footer, header {visibility: hidden;}
.stDeployButton {display: none;}

/* ══════════════════════════════════════════════
   ANIMATED BACKGROUND
   ══════════════════════════════════════════════ */
.animated-bg {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -1;
    overflow: hidden;
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
}

.floating-orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(60px);
    opacity: 0.5;
    animation: float 8s ease-in-out infinite;
}

.orb-1 {
    width: 400px;
    height: 400px;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    top: -100px;
    left: -100px;
    animation-delay: 0s;
}

.orb-2 {
    width: 300px;
    height: 300px;
    background: linear-gradient(135deg, #06b6d4, #0891b2);
    bottom: -50px;
    right: -50px;
    animation-delay: 2s;
}

.orb-3 {
    width: 200px;
    height: 200px;
    background: linear-gradient(135deg, #f43f5e, #ec4899);
    top: 50%;
    left: 50%;
    animation-delay: 4s;
}

@keyframes float {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    50% { transform: translateY(-30px) rotate(5deg); }
}

/* ══════════════════════════════════════════════
   HERO SECTION
   ══════════════════════════════════════════════ */
.hero-section {
    text-align: center;
    padding: 2rem 1rem 3rem;
    position: relative;
}

.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(139, 92, 246, 0.2));
    border: 1px solid rgba(139, 92, 246, 0.3);
    padding: 0.5rem 1.5rem;
    border-radius: 50px;
    font-size: 0.85rem;
    color: #a5b4fc;
    margin-bottom: 1.5rem;
    animation: pulse-glow 2s ease-in-out infinite;
}

@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 0 20px rgba(99, 102, 241, 0.3); }
    50% { box-shadow: 0 0 40px rgba(99, 102, 241, 0.6); }
}

.hero-icon {
    font-size: 5rem;
    margin-bottom: 1rem;
    animation: bounce-eye 3s ease-in-out infinite;
    display: inline-block;
}

@keyframes bounce-eye {
    0%, 100% { transform: scale(1) rotate(0deg); }
    25% { transform: scale(1.1) rotate(-5deg); }
    50% { transform: scale(1) rotate(0deg); }
    75% { transform: scale(1.1) rotate(5deg); }
}

.hero-title {
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #fff 0%, #a5b4fc 50%, #06b6d4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    letter-spacing: -2px;
    line-height: 1.1;
    animation: title-shine 3s ease-in-out infinite;
}

@keyframes title-shine {
    0%, 100% { filter: brightness(1); }
    50% { filter: brightness(1.2); }
}

.hero-subtitle {
    font-size: 1.2rem;
    color: #94a3b8;
    margin-top: 1rem;
    font-weight: 300;
    letter-spacing: 0.5px;
}

.hero-subtitle span {
    color: #06b6d4;
    font-weight: 500;
}

/* ══════════════════════════════════════════════
   GLASS CARD
   ══════════════════════════════════════════════ */
.glass-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    padding: 2rem;
    margin: 1rem 0;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    transition: all 0.4s ease;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 60px rgba(99, 102, 241, 0.2);
    border-color: rgba(99, 102, 241, 0.3);
}

.card-header {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 1.5rem;
}

.card-icon {
    width: 50px;
    height: 50px;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
}

.card-title {
    font-size: 1.3rem;
    font-weight: 600;
    color: #fff;
    margin: 0;
}

.card-subtitle {
    font-size: 0.9rem;
    color: #94a3b8;
    margin: 0;
}

/* ══════════════════════════════════════════════
   UPLOAD ZONE
   ══════════════════════════════════════════════ */
.upload-zone {
    border: 2px dashed rgba(99, 102, 241, 0.5);
    border-radius: 20px;
    padding: 3rem 2rem;
    text-align: center;
    background: rgba(99, 102, 241, 0.05);
    transition: all 0.3s ease;
    cursor: pointer;
}

.upload-zone:hover {
    border-color: #6366f1;
    background: rgba(99, 102, 241, 0.1);
    transform: scale(1.02);
}

.upload-icon {
    font-size: 4rem;
    margin-bottom: 1rem;
    animation: upload-bounce 2s ease-in-out infinite;
}

@keyframes upload-bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

.upload-text {
    color: #a5b4fc;
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
}

.upload-hint {
    color: #64748b;
    font-size: 0.85rem;
}

/* ══════════════════════════════════════════════
   ANALYZE BUTTON
   ══════════════════════════════════════════════ */
div.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #06b6d4 100%) !important;
    background-size: 200% 200% !important;
    animation: gradient-shift 3s ease infinite !important;
    color: white !important;
    border: none !important;
    border-radius: 16px !important;
    padding: 1rem 3rem !important;
    font-size: 1.2rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    box-shadow: 0 10px 40px rgba(99, 102, 241, 0.4) !important;
    transition: all 0.4s ease !important;
    width: 100%;
}

div.stButton > button:hover {
    transform: translateY(-3px) scale(1.02) !important;
    box-shadow: 0 15px 50px rgba(99, 102, 241, 0.6) !important;
}

@keyframes gradient-shift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* ══════════════════════════════════════════════
   RESULT CARDS
   ══════════════════════════════════════════════ */
.result-card {
    border-radius: 24px;
    padding: 2.5rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: result-appear 0.8s ease-out;
}

@keyframes result-appear {
    0% { opacity: 0; transform: translateY(30px) scale(0.9); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
}

.result-card.normal {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(6, 182, 212, 0.2));
    border: 2px solid rgba(16, 185, 129, 0.4);
}

.result-card.warning {
    background: linear-gradient(135deg, rgba(245, 158, 11, 0.2), rgba(251, 191, 36, 0.2));
    border: 2px solid rgba(245, 158, 11, 0.4);
}

.result-card.danger {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.2), rgba(244, 63, 94, 0.2));
    border: 2px solid rgba(239, 68, 68, 0.4);
}

.result-emoji {
    font-size: 4rem;
    margin-bottom: 1rem;
    animation: emoji-pop 0.6s ease-out 0.3s both;
}

@keyframes emoji-pop {
    0% { transform: scale(0); }
    50% { transform: scale(1.3); }
    100% { transform: scale(1); }
}

.result-title {
    font-size: 2rem;
    font-weight: 700;
    margin: 0.5rem 0;
    animation: text-slide 0.6s ease-out 0.4s both;
}

@keyframes text-slide {
    0% { opacity: 0; transform: translateY(20px); }
    100% { opacity: 1; transform: translateY(0); }
}

.result-card.normal .result-title { color: #10b981; }
.result-card.warning .result-title { color: #f59e0b; }
.result-card.danger .result-title { color: #ef4444; }

/* ══════════════════════════════════════════════
   CONFIDENCE GAUGE
   ══════════════════════════════════════════════ */
.gauge-wrapper {
    max-width: 400px;
    margin: 2rem auto;
    animation: gauge-appear 0.8s ease-out 0.5s both;
}

@keyframes gauge-appear {
    0% { opacity: 0; transform: scaleX(0); }
    100% { opacity: 1; transform: scaleX(1); }
}

.gauge-labels {
    display: flex;
    justify-content: space-between;
    margin-bottom: 0.5rem;
    color: #94a3b8;
    font-size: 0.9rem;
}

.gauge-value {
    font-weight: 700;
    font-size: 1.1rem;
}

.gauge-bar {
    height: 16px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 50px;
    overflow: hidden;
    position: relative;
}

.gauge-fill {
    height: 100%;
    border-radius: 50px;
    position: relative;
    transition: width 1.5s ease-out;
}

.gauge-fill.green {
    background: linear-gradient(90deg, #10b981, #06b6d4);
    box-shadow: 0 0 20px rgba(16, 185, 129, 0.5);
}

.gauge-fill.yellow {
    background: linear-gradient(90deg, #f59e0b, #fbbf24);
    box-shadow: 0 0 20px rgba(245, 158, 11, 0.5);
}

.gauge-fill.red {
    background: linear-gradient(90deg, #ef4444, #f43f5e);
    box-shadow: 0 0 20px rgba(239, 68, 68, 0.5);
}

.gauge-fill::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    animation: gauge-shine 2s ease-in-out infinite;
}

@keyframes gauge-shine {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(100%); }
}

/* ══════════════════════════════════════════════
   INFO BOXES
   ══════════════════════════════════════════════ */
.info-box {
    background: rgba(99, 102, 241, 0.1);
    border-left: 4px solid #6366f1;
    border-radius: 0 16px 16px 0;
    padding: 1.5rem;
    margin: 1rem 0;
    color: #e2e8f0;
    animation: info-slide 0.6s ease-out 0.6s both;
}

@keyframes info-slide {
    0% { opacity: 0; transform: translateX(-30px); }
    100% { opacity: 1; transform: translateX(0); }
}

.info-box-title {
    font-weight: 600;
    color: #a5b4fc;
    margin-bottom: 0.8rem;
    font-size: 1rem;
}

.reco-box {
    background: linear-gradient(135deg, rgba(245, 158, 11, 0.1), rgba(251, 191, 36, 0.1));
    border-left: 4px solid #f59e0b;
    border-radius: 0 16px 16px 0;
    padding: 1.5rem;
    margin: 1rem 0;
    color: #fef3c7;
    animation: info-slide 0.6s ease-out 0.7s both;
}

.reco-box-title {
    font-weight: 600;
    color: #fcd34d;
    margin-bottom: 0.8rem;
    font-size: 1rem;
}

/* ══════════════════════════════════════════════
   DISCLAIMER
   ══════════════════════════════════════════════ */
.disclaimer {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(244, 63, 94, 0.1));
    border: 1px solid rgba(239, 68, 68, 0.3);
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin: 1.5rem 0;
    font-size: 0.9rem;
    color: #fca5a5;
    text-align: center;
    animation: disclaimer-pulse 3s ease-in-out infinite;
}

@keyframes disclaimer-pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.2); }
    50% { box-shadow: 0 0 20px 5px rgba(239, 68, 68, 0.1); }
}

/* ══════════════════════════════════════════════
   FEATURES GRID
   ══════════════════════════════════════════════ */
.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
    margin: 2rem 0;
}

.feature-item {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
}

.feature-item:hover {
    background: rgba(99, 102, 241, 0.1);
    border-color: rgba(99, 102, 241, 0.3);
    transform: translateY(-5px);
}

.feature-icon {
    font-size: 2.5rem;
    margin-bottom: 1rem;
}

.feature-name {
    color: #fff;
    font-weight: 600;
    margin-bottom: 0.3rem;
}

.feature-desc {
    color: #94a3b8;
    font-size: 0.85rem;
}

/* ══════════════════════════════════════════════
   FOOTER
   ══════════════════════════════════════════════ */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 0.85rem;
    padding: 3rem 1rem;
    margin-top: 2rem;
}

.footer a {
    color: #6366f1;
    text-decoration: none;
}

/* ══════════════════════════════════════════════
   LOADING ANIMATION
   ══════════════════════════════════════════════ */
.loading-container {
    text-align: center;
    padding: 3rem;
}

.loading-eye {
    font-size: 4rem;
    animation: loading-scan 1.5s ease-in-out infinite;
}

@keyframes loading-scan {
    0%, 100% { transform: scale(1); filter: hue-rotate(0deg); }
    50% { transform: scale(1.2); filter: hue-rotate(180deg); }
}

.loading-text {
    color: #a5b4fc;
    font-size: 1.1rem;
    margin-top: 1rem;
    animation: loading-dots 1.5s ease-in-out infinite;
}

@keyframes loading-dots {
    0%, 100% { opacity: 0.5; }
    50% { opacity: 1; }
}

/* ══════════════════════════════════════════════
   STREAMLIT OVERRIDES
   ══════════════════════════════════════════════ */
[data-testid="stFileUploader"] {
    background: transparent !important;
}

[data-testid="stFileUploader"] > div {
    background: rgba(99, 102, 241, 0.05) !important;
    border: 2px dashed rgba(99, 102, 241, 0.4) !important;
    border-radius: 20px !important;
    padding: 2rem !important;
    transition: all 0.3s ease !important;
}

[data-testid="stFileUploader"] > div:hover {
    border-color: #6366f1 !important;
    background: rgba(99, 102, 241, 0.1) !important;
}

[data-testid="stFileUploader"] label {
    color: #a5b4fc !important;
}

.stImage {
    border-radius: 16px;
    overflow: hidden;
}

/* Spinner customization */
.stSpinner > div {
    border-color: #6366f1 !important;
}

</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CONDITION INFO
# ─────────────────────────────────────────────
CONDITION_INFO = {
    "normal": {
        "label": "Œil en bonne santé",
        "emoji": "✨",
        "banner_class": "normal",
        "description": (
            "Excellente nouvelle ! L'analyse de votre image n'a révélé aucun signe "
            "apparent de maladie oculaire. Votre œil présente des caractéristiques "
            "normales et saines."
        ),
        "recommendation": (
            "Continuez à prendre soin de votre vue ! Un contrôle ophtalmologique "
            "annuel est recommandé pour maintenir une vision optimale. Protégez "
            "vos yeux du soleil et faites des pauses lors d'une utilisation prolongée des écrans."
        ),
    },
    "cataract": {
        "label": "Signes de Cataracte détectés",
        "emoji": "🔍",
        "banner_class": "warning",
        "description": (
            "La cataracte est une opacification du cristallin, la lentille naturelle "
            "de l'œil. Elle peut causer une vision floue, une sensibilité accrue à la "
            "lumière et une perception altérée des couleurs. Cette condition est très "
            "courante après 60 ans et se traite efficacement."
        ),
        "recommendation": (
            "Nous vous conseillons de <strong>prendre rendez-vous avec un ophtalmologue</strong> "
            "dans les prochaines semaines. La chirurgie de la cataracte est l'une des "
            "interventions les plus sûres et les plus pratiquées au monde, avec un "
            "excellent taux de succès."
        ),
    },
    "glaucoma": {
        "label": "Signes de Glaucome détectés",
        "emoji": "⚠️",
        "banner_class": "danger",
        "description": (
            "Le glaucome est une maladie qui affecte le nerf optique, souvent liée "
            "à une pression élevée dans l'œil. Sans traitement, il peut entraîner "
            "une perte progressive de la vision, d'abord périphérique puis centrale."
        ),
        "recommendation": (
            "🚨 <strong>Consultez un ophtalmologue rapidement</strong>. Le glaucome "
            "détecté précocement peut être contrôlé efficacement grâce à des gouttes "
            "oculaires, un traitement laser ou une chirurgie. Un diagnostic rapide "
            "est essentiel pour préserver votre vision."
        ),
    },
    "diabetic_retinopathy": {
        "label": "Signes de Rétinopathie Diabétique",
        "emoji": "🩺",
        "banner_class": "danger",
        "description": (
            "La rétinopathie diabétique est une complication du diabète qui affecte "
            "les vaisseaux sanguins de la rétine. Elle peut provoquer des micro-hémorragies, "
            "un gonflement de la rétine et, si non traitée, une perte de vision."
        ),
        "recommendation": (
            "🚨 <strong>Consultez rapidement un ophtalmologue ET votre médecin traitant</strong>. "
            "Un contrôle régulier de votre glycémie et de votre tension artérielle est "
            "essentiel. Des traitements existent pour ralentir ou stopper la progression "
            "de cette maladie."
        ),
    },
}

CLASS_NAME_MAP = {
    "normal": "normal",
    "cataract": "cataract",
    "glaucoma": "glaucoma",
    "diabetic_retinopathy": "diabetic_retinopathy",
}


# ─────────────────────────────────────────────
# MODEL LOADING
# ─────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_model():
    """Charge le modèle ResNet50."""
    model_path = os.path.join(os.path.dirname(__file__), "resnet50_eye_disease_model.pth")
    
    device = torch.device("cpu")
    checkpoint = torch.load(model_path, map_location=device, weights_only=False)
    
    idx_to_class = checkpoint.get("idx_to_class", {
        0: "cataract", 
        1: "diabetic_retinopathy", 
        2: "glaucoma", 
        3: "normal"
    })
    num_classes = len(idx_to_class)
    
    # Reconstruire le modèle avec la même architecture
    model = models.resnet50(weights=None)
    
    # Détecter l'architecture du classifier depuis le state_dict
    state_dict = checkpoint["model_state_dict"]
    
    # Chercher les clés du classifier pour déterminer l'architecture
    fc_keys = [k for k in state_dict.keys() if k.startswith("fc.")]
    
    if "fc.1.weight" in state_dict:
        # Architecture Sequential : Dropout(0), Linear(1), ReLU(2), Dropout(3), Linear(4)
        # Les indices 0, 2, 3 sont Dropout/ReLU (pas de poids)
        # Les indices 1, 4 sont Linear (ont des poids)
        in_features_1 = state_dict["fc.1.weight"].shape[1]  # 2048
        out_features_1 = state_dict["fc.1.weight"].shape[0]  # 512
        out_features_2 = state_dict["fc.4.weight"].shape[0]  # num_classes
        
        model.fc = nn.Sequential(
            nn.Dropout(p=0.3),           # index 0
            nn.Linear(in_features_1, out_features_1),  # index 1
            nn.ReLU(),                   # index 2
            nn.Dropout(p=0.3),           # index 3
            nn.Linear(out_features_1, out_features_2)  # index 4
        )
    elif "fc.0.weight" in state_dict:
        # Architecture Sequential commençant par Linear
        in_features = state_dict["fc.0.weight"].shape[1]
        out_features = state_dict["fc.0.weight"].shape[0]
        model.fc = nn.Sequential(
            nn.Linear(in_features, out_features)
        )
    else:
        # Architecture simple avec juste fc.weight et fc.bias
        model.fc = nn.Linear(model.fc.in_features, num_classes)
    
    model.load_state_dict(state_dict)
    model.eval()
    
    return model, idx_to_class


def preprocess_image(image: Image.Image) -> torch.Tensor:
    """Prétraitement de l'image."""
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225],
        ),
    ])
    return transform(image).unsqueeze(0)


def predict(model, image: Image.Image, idx_to_class: dict):
    """Prédiction sur l'image."""
    tensor = preprocess_image(image)
    with torch.no_grad():
        outputs = model(tensor)
        probabilities = torch.nn.functional.softmax(outputs, dim=1)
        confidence, predicted_idx = torch.max(probabilities, 1)
    
    predicted_class = idx_to_class[predicted_idx.item()]
    return predicted_class, confidence.item() * 100, probabilities[0]


def render_gauge(confidence: float, banner_class: str):
    """Affiche une jauge de confiance animée."""
    color = "green" if banner_class == "normal" else ("yellow" if banner_class == "warning" else "red")
    
    st.markdown(f"""
    <div class="gauge-wrapper">
        <div class="gauge-labels">
            <span>Niveau de confiance</span>
            <span class="gauge-value" style="color: {'#10b981' if color == 'green' else '#f59e0b' if color == 'yellow' else '#ef4444'}">
                {confidence:.1f}%
            </span>
        </div>
        <div class="gauge-bar">
            <div class="gauge-fill {color}" style="width: {confidence}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN APPLICATION
# ─────────────────────────────────────────────
def main():
    # Animated background
    st.markdown("""
    <div class="animated-bg">
        <div class="floating-orb orb-1"></div>
        <div class="floating-orb orb-2"></div>
        <div class="floating-orb orb-3"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <div class="hero-badge">🚀 Intelligence Artificielle Médicale</div>
        <div class="hero-icon">👁️</div>
        <h1 class="hero-title">VisionAI Pro</h1>
        <p class="hero-subtitle">
            Analyse intelligente de la <span>santé oculaire</span> en quelques secondes
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features Grid
    st.markdown("""
    <div class="features-grid">
        <div class="feature-item">
            <div class="feature-icon">🎯</div>
            <div class="feature-name">Précision élevée</div>
            <div class="feature-desc">Analyse fiable par IA</div>
        </div>
        <div class="feature-item">
            <div class="feature-icon">⚡</div>
            <div class="feature-name">Résultat instantané</div>
            <div class="feature-desc">En moins de 5 secondes</div>
        </div>
        <div class="feature-item">
            <div class="feature-icon">🔒</div>
            <div class="feature-name">100% Sécurisé</div>
            <div class="feature-desc">Vos données restent privées</div>
        </div>
        <div class="feature-item">
            <div class="feature-icon">📱</div>
            <div class="feature-name">Simple à utiliser</div>
            <div class="feature-desc">Uploadez et analysez</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Disclaimer
    st.markdown("""
    <div class="disclaimer">
        ⚕️ <strong>Important</strong> — Cet outil fournit une analyse préliminaire à titre informatif. 
        Il ne remplace <strong>jamais</strong> un diagnostic médical professionnel. 
        Consultez toujours un ophtalmologue qualifié.
    </div>
    """, unsafe_allow_html=True)
    
    # Upload Section
    st.markdown("""
    <div class="glass-card">
        <div class="card-header">
            <div class="card-icon">📤</div>
            <div>
                <h2 class="card-title">Envoyez votre image</h2>
                <p class="card-subtitle">Photo du fond d'œil de préférence</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Glissez-déposez une image ou cliquez pour parcourir",
        type=["jpg", "jpeg", "png", "bmp", "webp"],
        label_visibility="collapsed",
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        
        # Display uploaded image
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div class="glass-card" style="text-align: center;">
                <div class="card-header" style="justify-content: center;">
                    <div class="card-icon">🖼️</div>
                    <h2 class="card-title">Image importée</h2>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # FIX: use_column_width instead of use_container_width
            st.image(image, use_column_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Analyze button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            analyze_clicked = st.button("🔬 Lancer l'analyse")
        
        if analyze_clicked:
            # Loading animation
            with st.spinner(""):
                st.markdown("""
                <div class="loading-container">
                    <div class="loading-eye">👁️</div>
                    <div class="loading-text">Analyse en cours...</div>
                </div>
                """, unsafe_allow_html=True)
                
                time.sleep(1.5)  # Simulated delay for effect
                
                try:
                    model, idx_to_class = load_model()
                    predicted_class, confidence, all_probs = predict(model, image, idx_to_class)
                    
                    # Normalize class name
                    class_key = predicted_class.lower().strip().replace(" ", "_")
                    condition_key = CLASS_NAME_MAP.get(class_key, "normal")
                    
                    if condition_key not in CONDITION_INFO:
                        for key in CLASS_NAME_MAP:
                            if key in class_key or class_key in key:
                                condition_key = CLASS_NAME_MAP[key]
                                break
                    
                    info = CONDITION_INFO.get(condition_key, CONDITION_INFO["normal"])
                    
                    # Clear loading
                    st.markdown("<div style='height: 1px;'></div>", unsafe_allow_html=True)
                    
                    # Result Card
                    st.markdown(f"""
                    <div class="result-card {info['banner_class']}">
                        <div class="result-emoji">{info['emoji']}</div>
                        <h2 class="result-title">{info['label']}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Confidence Gauge
                    render_gauge(confidence, info["banner_class"])
                    
                    # Info Box
                    st.markdown(f"""
                    <div class="info-box">
                        <div class="info-box-title">💡 Qu'est-ce que cela signifie ?</div>
                        {info['description']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Recommendation Box
                    st.markdown(f"""
                    <div class="reco-box">
                        <div class="reco-box-title">👨‍⚕️ Notre recommandation</div>
                        {info['recommendation']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Final disclaimer
                    st.markdown("""
                    <div class="disclaimer" style="margin-top: 2rem;">
                        🔒 Cette analyse est automatique et ne constitue pas un avis médical. 
                        En cas de doute, consultez un professionnel de santé.
                    </div>
                    """, unsafe_allow_html=True)
                    
                except Exception as e:
                    st.error("❌ Une erreur est survenue. Vérifiez que l'image est valide.")
                    st.exception(e)
    
    # About Section
    st.markdown("""
    <div class="glass-card" style="margin-top: 3rem;">
        <div class="card-header">
            <div class="card-icon">ℹ️</div>
            <div>
                <h2 class="card-title">À propos de VisionAI Pro</h2>
                <p class="card-subtitle">Comment fonctionne notre outil</p>
            </div>
        </div>
        <div style="color: #94a3b8; line-height: 1.8;">
            <p>
                <strong style="color: #fff;">VisionAI Pro</strong> utilise l'intelligence artificielle 
                pour analyser des images de l'œil et détecter d'éventuels signes de maladies oculaires.
            </p>
            <p style="margin-top: 1rem;"><strong style="color: #a5b4fc;">Conditions analysées :</strong></p>
            <ul style="margin-left: 1.5rem;">
                <li>✅ <strong>Œil sain</strong> — Aucune anomalie apparente</li>
                <li>🔍 <strong>Cataracte</strong> — Opacification du cristallin</li>
                <li>⚠️ <strong>Glaucome</strong> — Atteinte du nerf optique</li>
                <li>🩺 <strong>Rétinopathie diabétique</strong> — Complications du diabète</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>Fait avec ❤️ — Projet Deep Learning 2026</p>
        <p style="font-size: 0.75rem; margin-top: 0.5rem;">
            Powered by PyTorch & Streamlit
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()