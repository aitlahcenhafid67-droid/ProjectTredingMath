# 📊 Plateforme d'Analyse Financière

**Projet de Mathématiques Appliquées à la Finance**  
Encadrant : M. Hamza Saber

## 🎯 Description

Application simple d'analyse financière permettant de :
- Télécharger des données financières en temps réel
- Calculer des rendements et statistiques
- Visualiser des indicateurs techniques
- Tester une stratégie de trading basique

## 🚀 Installation

### 1. Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### 2. Installation des dépendances

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Sur Windows :
venv\Scripts\activate
# Sur Mac/Linux :
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

## ▶️ Lancement de l'application

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse : `http://localhost:8501`

## 📖 Utilisation

### Étape 1 : Sélectionner un actif
Dans la barre latérale gauche, choisissez :
- **Actif** : AAPL, MSFT, BTC-USD, etc.
- **Date début et fin** : Période d'analyse
- Cliquez sur **"Charger les données"**

### Étape 2 : Explorer les analyses

L'application affiche automatiquement :

#### 1️⃣ Données et Rendements
- Tableau OHLC (Open, High, Low, Close)
- Rendements arithmétiques : `R_t = (P_t - P_t-1) / P_t-1`
- Rendements logarithmiques : `r_t = ln(P_t / P_t-1)`

#### 2️⃣ Statistiques Descriptives
- Moyenne, médiane, écart-type
- Volatilité annualisée : `σ_annuel = σ_quotidien × √252`
- Skewness et Kurtosis
- Test de normalité (Jarque-Bera)
- Histogramme des rendements

#### 3️⃣ Indicateurs Techniques
- **SMA 20 et 50** : Moyennes mobiles simples
- **RSI** : Relative Strength Index (sur-achat > 70, sur-vente < 30)
- **Bandes de Bollinger** : Indicateur de volatilité

#### 4️⃣ Backtesting de Stratégie
- **Stratégie** : Croisement de moyennes mobiles
  - Achat quand SMA(20) > SMA(50)
  - Vente quand SMA(20) < SMA(50)
- **Métriques** :
  - Rendement total
  - Ratio de Sharpe
  - Drawdown maximum
  - Nombre de trades

## 📊 Formules Mathématiques Utilisées

### Rendements
- **Arithmétique** : `R_t = (P_t - P_t-1) / P_t-1`
- **Logarithmique** : `r_t = ln(P_t / P_t-1)`

### Statistiques
- **Moyenne** : `μ = (1/n) × Σ R_i`
- **Écart-type** : `σ = √[(1/(n-1)) × Σ(R_i - μ)²]`
- **Volatilité annualisée** : `σ_annuel = σ_quotidien × √252`

### Indicateurs Techniques
- **SMA** : `SMA_n(t) = (1/n) × Σ P_t-i`
- **RSI** : `RSI = 100 - 100/(1 + RS)` où `RS = Gains moyens / Pertes moyennes`
- **Bollinger** : `BB_sup = SMA + 2σ` et `BB_inf = SMA - 2σ`

### Performance
- **Rendement stratégie** : `R_strat_t = Position_t-1 × R_actif_t`
- **Capital** : `C_t = C_t-1 × (1 + R_strat_t)`
- **Sharpe** : `(Moyenne(R_strat) / σ_strat) × √252`

## 🔧 Technologies Utilisées

- **Streamlit** : Framework d'application web
- **yfinance** : Téléchargement de données financières
- **Pandas** : Manipulation de données
- **NumPy** : Calculs numériques
- **Plotly** : Visualisations interactives
- **SciPy** : Tests statistiques

## 📝 Structure du Projet

```
projet/
│
├── app.py                 # Application principale
├── requirements.txt       # Dépendances Python
└── README.md             # Ce fichier
```

## 🎓 Fonctionnalités Implémentées

✅ Acquisition de données via API (yfinance)  
✅ Calcul de rendements arithmétiques et logarithmiques  
✅ Statistiques descriptives complètes  
✅ Tests de normalité  
✅ Indicateurs techniques (SMA, RSI, Bollinger)  
✅ Backtesting de stratégie  
✅ Métriques de performance (Sharpe, Drawdown, etc.)  
✅ Visualisations interactives  
✅ Interface intuitive type TradingView  

## 🚧 Améliorations Possibles

- Ajouter plus d'indicateurs (MACD, EMA)
- Implémenter d'autres stratégies
- Ajouter des frais de transaction
- Permettre le chargement de fichiers CSV
- Ajouter des alertes personnalisées
- Mode multi-actifs avec corrélations

## ⚠️ Notes Importantes

- Les données sont téléchargées en temps réel via Yahoo Finance
- Les performances passées ne garantissent pas les performances futures
- Ce projet est à but pédagogique uniquement
- Ne constitue pas un conseil en investissement

## 👨‍🎓 Auteur

Projet réalisé dans le cadre du module "Mathématiques appliquées au traitement des données"

## 📧 Support

Pour toute question sur l'utilisation ou les calculs mathématiques, référez-vous au cahier des charges ou contactez l'encadrant.

---

*Bon courage pour votre projet ! 🚀*