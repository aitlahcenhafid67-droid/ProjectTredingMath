import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from scipy import stats
from datetime import datetime, timedelta

# Configuration de la page
st.set_page_config(page_title="Analyse Financière", layout="wide")

# ============================================================================
# TITRE ET CONFIGURATION
# ============================================================================
st.title("📊 Plateforme d'Analyse Financière")
st.markdown("*Projet de Mathématiques Appliquées à la Finance*")

# Sidebar pour la configuration
st.sidebar.header("⚙️ Configuration")

# Sélection de l'actif
actif = st.sidebar.selectbox(
    "Actif financier",
    ["AAPL", "MSFT", "GOOGL", "BTC-USD", "ETH-USD", "EUR=X"]
)

# Période d'étude
col1, col2 = st.sidebar.columns(2)
date_debut = col1.date_input("Date début", datetime.now() - timedelta(days=365))
date_fin = col2.date_input("Date fin", datetime.now())

# Bouton de chargement
if st.sidebar.button("🔄 Charger les données"):
    st.session_state.load_data = True

# ============================================================================
# 1. ACQUISITION DES DONNÉES
# ============================================================================
@st.cache_data
def charger_donnees(ticker, debut, fin):
    """Télécharge les données financières via yfinance"""
    data = yf.download(ticker, start=debut, end=fin, progress=False)
    # Si multi-colonnes, aplatir le DataFrame
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    return data

if 'load_data' in st.session_state:
    with st.spinner("Chargement des données..."):
        df = charger_donnees(actif, date_debut, date_fin)
    
    if len(df) > 0:
        st.success(f"✅ {len(df)} jours de données chargées pour {actif}")
        
        # ====================================================================
        # 2. TRAITEMENT MATHÉMATIQUE DES DONNÉES
        # ====================================================================
        st.header("📈 1. Données et Rendements")
        
        # Calcul des rendements arithmétiques: R_t = (P_t - P_t-1) / P_t-1
        df['Rendement_Arith'] = df['Close'].pct_change()
        
        # Calcul des rendements logarithmiques: r_t = ln(P_t / P_t-1)
        df['Rendement_Log'] = np.log(df['Close'] / df['Close'].shift(1))
        
        # Affichage des données récentes
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Données OHLC récentes")
            st.dataframe(df[['Open', 'High', 'Low', 'Close', 'Volume']].tail(10))
        
        with col2:
            st.subheader("Rendements calculés")
            st.dataframe(df[['Close', 'Rendement_Arith', 'Rendement_Log']].tail(10))
        
        # ====================================================================
        # 3. PROBABILITÉS ET STATISTIQUES
        # ====================================================================
        st.header("📊 2. Statistiques Descriptives")
        
        # Retirer les NaN
        rendements = df['Rendement_Arith'].dropna()
        
        # Calcul des statistiques
        moyenne = rendements.mean()
        mediane = rendements.median()
        ecart_type = rendements.std()
        variance = rendements.var()
        
        # Volatilité annualisée: σ_annuel = σ_quotidien × √252
        volatilite_annuelle = ecart_type * np.sqrt(252)
        
        # Skewness et Kurtosis
        skewness = stats.skew(rendements)
        kurtosis = stats.kurtosis(rendements)
        
        # Affichage des statistiques
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Moyenne", f"{moyenne:.4%}")
        col2.metric("Écart-type", f"{ecart_type:.4%}")
        col3.metric("Volatilité annuelle", f"{volatilite_annuelle:.2%}")
        col4.metric("Médiane", f"{mediane:.4%}")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Min", f"{rendements.min():.4%}")
        col2.metric("Max", f"{rendements.max():.4%}")
        col3.metric("Skewness", f"{skewness:.4f}")
        col4.metric("Kurtosis", f"{kurtosis:.4f}")
        
        # Test de normalité (Jarque-Bera)
        _, p_value = stats.jarque_bera(rendements)
        st.info(f"📌 Test de normalité (Jarque-Bera): p-value = {p_value:.4f} - " + 
                ("Distribution NON normale" if p_value < 0.05 else "Distribution normale"))
        
        # Histogramme des rendements
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(
            x=rendements,
            nbinsx=50,
            name="Rendements"
        ))
        fig_hist.update_layout(
            title="Distribution des rendements",
            xaxis_title="Rendement",
            yaxis_title="Fréquence",
            height=400
        )
        st.plotly_chart(fig_hist, use_container_width=True)
        
        # ====================================================================
        # 4. INDICATEURS TECHNIQUES
        # ====================================================================
        st.header("📉 3. Indicateurs Techniques")
        
        # SMA - Moyenne Mobile Simple: SMA_n(t) = (1/n) * Σ P_t-i
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        
        # RSI - Relative Strength Index
        def calculer_rsi(data, periode=14):
            delta = data.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=periode).mean()
            perte = (-delta.where(delta < 0, 0)).rolling(window=periode).mean()
            rs = gain / perte
            rsi = 100 - (100 / (1 + rs))
            return rsi
        
        df['RSI'] = calculer_rsi(df['Close'])
        
        # Bandes de Bollinger
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        df['BB_Upper'] = df['BB_Middle'] + 2 * df['Close'].rolling(window=20).std()
        df['BB_Lower'] = df['BB_Middle'] - 2 * df['Close'].rolling(window=20).std()
        
        # Graphique principal avec indicateurs
        fig = make_subplots(
            rows=2, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.05,
            row_heights=[0.7, 0.3],
            subplot_titles=("Prix et Moyennes Mobiles", "RSI")
        )
        
        # Prix et SMA
        fig.add_trace(go.Scatter(x=df.index, y=df['Close'], name='Prix', line=dict(color='blue')), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['SMA_20'], name='SMA 20', line=dict(color='orange')), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], name='SMA 50', line=dict(color='red')), row=1, col=1)
        
        # Bandes de Bollinger
        fig.add_trace(go.Scatter(x=df.index, y=df['BB_Upper'], name='BB Sup', line=dict(dash='dash', color='gray')), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['BB_Lower'], name='BB Inf', line=dict(dash='dash', color='gray'), fill='tonexty'), row=1, col=1)
        
        # RSI
        fig.add_trace(go.Scatter(x=df.index, y=df['RSI'], name='RSI', line=dict(color='purple')), row=2, col=1)
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
        
        fig.update_layout(height=700, showlegend=True)
        fig.update_yaxes(title_text="Prix", row=1, col=1)
        fig.update_yaxes(title_text="RSI", row=2, col=1)
        st.plotly_chart(fig, use_container_width=True)
        
        # ====================================================================
        # 5. BACKTESTING - STRATÉGIE CROISEMENT DE MOYENNES MOBILES
        # ====================================================================
        st.header("🎯 4. Backtesting de Stratégie")
        
        st.markdown("""
        **Stratégie**: Croisement de moyennes mobiles
        - 📈 **Signal d'ACHAT**: SMA(20) dépasse SMA(50)
        - 📉 **Signal de VENTE**: SMA(20) passe sous SMA(50)
        """)
        
        # Génération des signaux
        df['Signal'] = 0
        df.loc[df['SMA_20'] > df['SMA_50'], 'Signal'] = 1  # Position longue
        df.loc[df['SMA_20'] <= df['SMA_50'], 'Signal'] = 0  # Pas de position
        
        # Calcul des positions (décalage d'un jour pour éviter le look-ahead bias)
        df['Position'] = df['Signal'].shift(1)
        
        # Calcul des rendements de la stratégie: R_strat_t = Position_t-1 × R_actif_t
        df['Rendement_Strat'] = df['Position'] * df['Rendement_Arith']
        
        # Capital initial
        capital_initial = 1000
        
        # Évolution du capital: C_t = C_t-1 × (1 + R_strat_t)
        df['Capital_Strat'] = capital_initial * (1 + df['Rendement_Strat']).cumprod()
        df['Capital_BuyHold'] = capital_initial * (1 + df['Rendement_Arith']).cumprod()
        
        # Métriques de performance
        rendement_total_strat = (df['Capital_Strat'].iloc[-1] - capital_initial) / capital_initial
        rendement_total_bh = (df['Capital_BuyHold'].iloc[-1] - capital_initial) / capital_initial
        
        volatilite_strat = df['Rendement_Strat'].std() * np.sqrt(252)
        
        # Ratio de Sharpe: moyenne(R_strat) / σ_strat × √252
        sharpe_ratio = (df['Rendement_Strat'].mean() / df['Rendement_Strat'].std()) * np.sqrt(252) if df['Rendement_Strat'].std() > 0 else 0
        
        # Drawdown maximum
        cumul = (1 + df['Rendement_Strat']).cumprod()
        running_max = cumul.expanding().max()
        drawdown = (cumul - running_max) / running_max
        max_drawdown = drawdown.min()
        
        # Nombre de trades
        nombre_trades = df['Position'].diff().abs().sum() / 2
        
        # Affichage des métriques
        col1, col2, col3 = st.columns(3)
        col1.metric("Rendement Stratégie", f"{rendement_total_strat:.2%}")
        col2.metric("Rendement Buy & Hold", f"{rendement_total_bh:.2%}")
        col3.metric("Différence", f"{(rendement_total_strat - rendement_total_bh):.2%}")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Ratio de Sharpe", f"{sharpe_ratio:.2f}")
        col2.metric("Drawdown Max", f"{max_drawdown:.2%}")
        col3.metric("Nombre de trades", f"{int(nombre_trades)}")
        
        # Graphique de l'évolution du capital
        fig_capital = go.Figure()
        fig_capital.add_trace(go.Scatter(
            x=df.index, 
            y=df['Capital_Strat'], 
            name='Stratégie',
            line=dict(color='green')
        ))
        fig_capital.add_trace(go.Scatter(
            x=df.index, 
            y=df['Capital_BuyHold'], 
            name='Buy & Hold',
            line=dict(color='blue', dash='dash')
        ))
        
        # Ajout des points d'entrée/sortie
        achats = df[df['Position'].diff() == 1]
        ventes = df[df['Position'].diff() == -1]
        
        fig_capital.add_trace(go.Scatter(
            x=achats.index,
            y=achats['Capital_Strat'],
            mode='markers',
            name='Achat',
            marker=dict(color='green', size=10, symbol='triangle-up')
        ))
        
        fig_capital.add_trace(go.Scatter(
            x=ventes.index,
            y=ventes['Capital_Strat'],
            mode='markers',
            name='Vente',
            marker=dict(color='red', size=10, symbol='triangle-down')
        ))
        
        fig_capital.update_layout(
            title=f"Évolution du Capital (Initial: {capital_initial}€)",
            xaxis_title="Date",
            yaxis_title="Capital (€)",
            height=500
        )
        st.plotly_chart(fig_capital, use_container_width=True)
        
        # Analyse critique
        st.subheader("💡 Analyse Critique")
        if rendement_total_strat > rendement_total_bh:
            st.success("✅ La stratégie a surperformé le Buy & Hold")
        else:
            st.warning("⚠️ La stratégie a sous-performé le Buy & Hold")
        
        st.markdown(f"""
        **Interprétation:**
        - La stratégie a réalisé **{int(nombre_trades)} transactions** sur la période
        - Le ratio de Sharpe de **{sharpe_ratio:.2f}** indique {'un bon' if sharpe_ratio > 1 else 'un faible'} rendement ajusté au risque
        - Le drawdown maximum de **{max_drawdown:.2%}** représente la perte maximale depuis un pic
        """)
        
    else:
        st.error("❌ Aucune donnée disponible pour cette période")
else:
    st.info("👈 Sélectionnez un actif et cliquez sur 'Charger les données' pour commencer")
    
# Footer
st.markdown("---")
st.markdown("*Projet de Mathématiques Appliquées - Encadrant: M. Hamza Saber*")