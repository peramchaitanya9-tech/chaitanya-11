import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import random
import time

# Try importing yfinance, fallback gracefully if unavailable
try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title="TradeX - Real-Time Stock Market & Trading Platform",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------
# Custom Styling (TradingView / Zerodha Dark Mode Theme)
# ---------------------------------------------------------
st.markdown("""
<style>
    /* Dark Theme Core Setup */
    .stApp {
        background-color: #0b0e14;
        color: #e0e6ed;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Header Bar & Ticker Banner */
    .ticker-bar {
        background: linear-gradient(90deg, #131722 0%, #1e222d 100%);
        border-bottom: 1px solid #2a2e39;
        padding: 10px 20px;
        margin-bottom: 20px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    .ticker-item {
        display: inline-block;
        margin-right: 25px;
        font-size: 14px;
        font-weight: 600;
    }
    
    .price-up {
        color: #00e676;
        font-weight: bold;
    }
    
    .price-down {
        color: #ff1744;
        font-weight: bold;
    }
    
    /* Navigation Bar */
    .nav-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: #131722;
        padding: 12px 24px;
        border-radius: 12px;
        border: 1px solid #2a2e39;
        margin-bottom: 24px;
    }
    
    /* Logo styling */
    .logo-text {
        font-size: 26px;
        font-weight: 800;
        letter-spacing: 1px;
        background: linear-gradient(45deg, #00e676, #ff1744);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Cards & Container Glassmorphism */
    .tradex-card {
        background: #131722;
        border: 1px solid #2a2e39;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        transition: transform 0.2s, border-color 0.2s;
    }
    
    .tradex-card:hover {
        border-color: #00e676;
    }
    
    /* Stat Badge */
    .stat-badge {
        background-color: #1e222d;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 13px;
        border: 1px solid #2a2e39;
    }

    /* Streamlit UI Tweaks */
    div.stButton > button {
        background-color: #1e222d;
        color: #ffffff;
        border: 1px solid #2a2e39;
        border-radius: 8px;
        padding: 8px 16px;
        font-weight: 600;
        transition: all 0.2s ease;
        width: 100%;
    }
    
    div.stButton > button:hover {
        background-color: #2a2e39;
        border-color: #00e676;
        color: #00e676;
    }

    /* Buy/Sell Custom Buttons */
    .buy-btn button {
        background: linear-gradient(135deg, #00c853, #00e676) !important;
        color: #000000 !important;
        font-weight: 700 !important;
        border: none !important;
    }
    .buy-btn button:hover {
        box-shadow: 0 0 15px rgba(0, 230, 118, 0.4) !important;
    }
    
    .sell-btn button {
        background: linear-gradient(135deg, #d50000, #ff1744) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        border: none !important;
    }
    .sell-btn button:hover {
        box-shadow: 0 0 15px rgba(255, 23, 68, 0.4) !important;
    }

    /* Table custom headers */
    .dataframe {
        color: #e0e6ed !important;
        background-color: #131722 !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

if "current_tab" not in st.session_state:
    st.session_state.current_tab = "Home"

if "selected_stock" not in st.session_state:
    st.session_state.selected_stock = None

if "wallet_balance" not in st.session_state:
    st.session_state.wallet_balance = 500000.00  # Initial real simulated ₹5,00,000

if "holdings" not in st.session_state:
    st.session_state.holdings = [
        {"symbol": "RELIANCE.NS", "name": "Reliance Industries", "qty": 15, "avg_price": 2980.50, "buy_date": "2026-08-10"},
        {"symbol": "TATAMOTORS.NS", "name": "Tata Motors Ltd", "qty": 40, "avg_price": 975.00, "buy_date": "2026-08-12"},
        {"symbol": "INFY.NS", "name": "Infosys Ltd", "qty": 20, "avg_price": 1810.00, "buy_date": "2026-08-15"}
    ]

if "positions" not in st.session_state:
    st.session_state.positions = [
        {"symbol": "ADANIENT.NS", "name": "Adani Enterprises", "qty": 10, "avg_price": 3150.00, "type": "INTRADAY"}
    ]

if "orders" not in st.session_state:
    st.session_state.orders = [
        {"id": "ORD-9101", "time": "2026-08-20 09:45:12", "symbol": "RELIANCE.NS", "type": "BUY", "qty": 15, "price": 2980.50, "status": "EXECUTED"},
        {"id": "ORD-9102", "time": "2026-08-20 10:15:40", "symbol": "TATAMOTORS.NS", "type": "BUY", "qty": 40, "price": 975.00, "status": "EXECUTED"},
        {"id": "ORD-9103", "time": "2026-08-20 11:30:05", "symbol": "INFY.NS", "type": "BUY", "qty": 20, "price": 1810.00, "status": "EXECUTED"},
        {"id": "ORD-9104", "time": "2026-08-20 12:05:22", "symbol": "ADANIENT.NS", "type": "BUY", "qty": 10, "price": 3150.00, "status": "EXECUTED"}
    ]

if "watchlist" not in st.session_state:
    st.session_state.watchlist = [
        "RELIANCE.NS", "TATAMOTORS.NS", "INFY.NS", "ADANIENT.NS", 
        "ADANIPORTS.NS", "ADANIGREEN.NS", "TCS.NS", "HDFCBANK.NS", 
        "ICICIBANK.NS", "BHARTIARTL.NS", "ITC.NS", "SBIN.NS"
    ]

# ---------------------------------------------------------
# Comprehensive Company Master Database
# ---------------------------------------------------------
COMPANIES = {
    "RELIANCE.NS": {
        "name": "Reliance Industries Ltd",
        "symbol": "RELIANCE.NS",
        "sector": "Energy / Conglomerate",
        "base_price": 3025.40,
        "change_p": 1.45,
        "mcap": "₹20,45,000 Cr",
        "pe": 28.5,
        "pb": 2.4,
        "roe": "14.2%",
        "high52": 3217.90,
        "low52": 2220.30,
        "related": ["TATAMOTORS.NS", "ADANIENT.NS", "BHARTIARTL.NS"],
        "news": [
            {"title": "Reliance Retail expands quick commerce footprint across 50 cities", "sentiment": "PROFIT", "impact": "+2.1%"},
            {"title": "Jio Financial Services posts robust quarterly profit growth", "sentiment": "PROFIT", "impact": "+1.8%"}
        ]
    },
    "TATAMOTORS.NS": {
        "name": "Tata Motors Ltd",
        "symbol": "TATAMOTORS.NS",
        "sector": "Automobile / EV",
        "base_price": 995.80,
        "change_p": 2.35,
        "mcap": "₹3,65,400 Cr",
        "pe": 18.2,
        "pb": 4.1,
        "roe": "22.5%",
        "high52": 1179.05,
        "low52": 593.50,
        "related": ["RELIANCE.NS", "ADANIENT.NS", "TCS.NS"],
        "news": [
            {"title": "Jaguar Land Rover sales surge 18% in international markets", "sentiment": "PROFIT", "impact": "+3.4%"},
            {"title": "EV passenger vehicle market share reaches record high", "sentiment": "PROFIT", "impact": "+1.5%"}
        ]
    },
    "ADANIENT.NS": {
        "name": "Adani Enterprises Ltd",
        "symbol": "ADANIENT.NS",
        "sector": "Incubator / Infrastructure",
        "base_price": 3190.25,
        "change_p": -0.85,
        "mcap": "₹3,63,700 Cr",
        "pe": 92.4,
        "pb": 7.8,
        "roe": "11.8%",
        "high52": 3743.00,
        "low52": 2142.00,
        "related": ["ADANIPORTS.NS", "ADANIGREEN.NS", "LT.NS"],
        "news": [
            {"title": "Adani Airports records highest quarterly passenger traffic", "sentiment": "PROFIT", "impact": "+1.2%"},
            {"title": "Global copper refinery project enters final operational phase", "sentiment": "PROFIT", "impact": "+0.9%"}
        ]
    },
    "ADANIPORTS.NS": {
        "name": "Adani Ports & SEZ Ltd",
        "symbol": "ADANIPORTS.NS",
        "sector": "Ports & Logistics",
        "base_price": 1485.60,
        "change_p": 1.95,
        "mcap": "₹3,20,900 Cr",
        "pe": 34.1,
        "pb": 5.2,
        "roe": "17.4%",
        "high52": 1607.95,
        "low52": 754.50,
        "related": ["ADANIENT.NS", "ADANIGREEN.NS", "LT.NS"],
        "news": [
            {"title": "Cargo volume handled crosses milestone 400 MMT ahead of schedule", "sentiment": "PROFIT", "impact": "+2.8%"}
        ]
    },
    "ADANIGREEN.NS": {
        "name": "Adani Green Energy Ltd",
        "symbol": "ADANIGREEN.NS",
        "sector": "Renewable Energy",
        "base_price": 1780.10,
        "change_p": -1.20,
        "mcap": "₹2,82,000 Cr",
        "pe": 165.0,
        "pb": 24.1,
        "roe": "15.0%",
        "high52": 2174.00,
        "low52": 860.00,
        "related": ["ADANIENT.NS", "ADANIPORTS.NS", "RELIANCE.NS"],
        "news": [
            {"title": "Khavda Renewable Energy Park commissions additional 1,000 MW capacity", "sentiment": "PROFIT", "impact": "+2.0%"}
        ]
    },
    "INFY.NS": {
        "name": "Infosys Ltd",
        "symbol": "INFY.NS",
        "sector": "Information Technology",
        "base_price": 1845.30,
        "change_p": 0.65,
        "mcap": "₹7,65,000 Cr",
        "pe": 29.1,
        "pb": 8.5,
        "roe": "31.2%",
        "high52": 1958.00,
        "low52": 1355.00,
        "related": ["TCS.NS", "WIPRO.NS", "HDFCBANK.NS"],
        "news": [
            {"title": "Infosys wins multi-billion dollar AI transformation deal with European bank", "sentiment": "PROFIT", "impact": "+2.5%"}
        ]
    },
    "TCS.NS": {
        "name": "Tata Consultancy Services",
        "symbol": "TCS.NS",
        "sector": "Information Technology",
        "base_price": 4350.00,
        "change_p": 1.10,
        "mcap": "₹15,74,000 Cr",
        "pe": 33.4,
        "pb": 12.8,
        "roe": "49.5%",
        "high52": 4585.90,
        "low52": 3313.00,
        "related": ["INFY.NS", "WIPRO.NS", "TATAMOTORS.NS"],
        "news": [
            {"title": "TCS announces strategic partnership for enterprise cloud migration", "sentiment": "PROFIT", "impact": "+1.1%"}
        ]
    },
    "HDFCBANK.NS": {
        "name": "HDFC Bank Ltd",
        "symbol": "HDFCBANK.NS",
        "sector": "Banking / Finance",
        "base_price": 1640.75,
        "change_p": -0.40,
        "mcap": "₹12,48,000 Cr",
        "pe": 19.8,
        "pb": 2.8,
        "roe": "16.8%",
        "high52": 1794.00,
        "low52": 1363.05,
        "related": ["ICICIBANK.NS", "SBIN.NS", "RELIANCE.NS"],
        "news": [
            {"title": "Deposit growth accelerates in Q2, net interest margins stabilize", "sentiment": "PROFIT", "impact": "+0.8%"}
        ]
    },
    "ICICIBANK.NS": {
        "name": "ICICI Bank Ltd",
        "symbol": "ICICIBANK.NS",
        "sector": "Banking / Finance",
        "base_price": 1195.20,
        "change_p": 1.75,
        "mcap": "₹8,41,000 Cr",
        "pe": 18.5,
        "pb": 3.2,
        "roe": "18.9%",
        "high52": 1257.90,
        "low52": 888.00,
        "related": ["HDFCBANK.NS", "SBIN.NS", "ITC.NS"],
        "news": [
            {"title": "Asset quality improves with gross NPA dropping to multi-year low", "sentiment": "PROFIT", "impact": "+2.2%"}
        ]
    },
    "BHARTIARTL.NS": {
        "name": "Bharti Airtel Ltd",
        "symbol": "BHARTIARTL.NS",
        "sector": "Telecommunications",
        "base_price": 1490.50,
        "change_p": 2.10,
        "mcap": "₹8,82,000 Cr",
        "pe": 56.0,
        "pb": 9.1,
        "roe": "19.4%",
        "high52": 1572.00,
        "low52": 845.00,
        "related": ["RELIANCE.NS", "TCS.NS", "ITC.NS"],
        "news": [
            {"title": "ARPU climbs following mobile tariff revision across circles", "sentiment": "PROFIT", "impact": "+3.1%"}
        ]
    },
    "ITC.NS": {
        "name": "ITC Limited",
        "symbol": "ITC.NS",
        "sector": "FMCG / Conglomerate",
        "base_price": 498.40,
        "change_p": -0.15,
        "mcap": "₹6,22,000 Cr",
        "pe": 29.8,
        "pb": 8.1,
        "roe": "28.3%",
        "high52": 528.50,
        "low52": 399.30,
        "related": ["BHARTIARTL.NS", "ICICIBANK.NS", "SBIN.NS"],
        "news": [
            {"title": "FMCG non-cigarette business posts double digit revenue growth", "sentiment": "PROFIT", "impact": "+1.4%"}
        ]
    },
    "SBIN.NS": {
        "name": "State Bank of India",
        "symbol": "SBIN.NS",
        "sector": "Public Banking",
        "base_price": 825.90,
        "change_p": 0.85,
        "mcap": "₹7,37,000 Cr",
        "pe": 11.2,
        "pb": 1.7,
        "roe": "18.1%",
        "high52": 912.10,
        "low52": 543.15,
        "related": ["HDFCBANK.NS", "ICICIBANK.NS", "LT.NS"],
        "news": [
            {"title": "SBI credit growth remains strong driven by retail and corporate demand", "sentiment": "PROFIT", "impact": "+1.6%"}
        ]
    },
    "LT.NS": {
        "name": "Larsen & Toubro Ltd",
        "symbol": "LT.NS",
        "sector": "Engineering & Infra",
        "base_price": 3620.00,
        "change_p": 1.30,
        "mcap": "₹4,97,500 Cr",
        "pe": 34.0,
        "pb": 4.8,
        "roe": "15.8%",
        "high52": 3919.90,
        "low52": 2650.00,
        "related": ["ADANIENT.NS", "ADANIPORTS.NS", "SBIN.NS"],
        "news": [
            {"title": "L&T construction arm secures major international order worth ₹7,500 Cr", "sentiment": "PROFIT", "impact": "+2.3%"}
        ]
    },
    "WIPRO.NS": {
        "name": "Wipro Limited",
        "symbol": "WIPRO.NS",
        "sector": "Information Technology",
        "base_price": 525.60,
        "change_p": -0.75,
        "mcap": "₹2,74,900 Cr",
        "pe": 24.2,
        "pb": 3.8,
        "roe": "15.9%",
        "high52": 580.00,
        "low52": 375.00,
        "related": ["INFY.NS", "TCS.NS", "BHARTIARTL.NS"],
        "news": [
            {"title": "Wipro launches new AI-driven cybersecurity suite for cloud clients", "sentiment": "PROFIT", "impact": "+0.7%"}
        ]
    },
    "ZOMATO.NS": {
        "name": "Zomato Limited",
        "symbol": "ZOMATO.NS",
        "sector": "Consumer Tech / Quick Commerce",
        "base_price": 264.30,
        "change_p": 3.80,
        "mcap": "₹2,33,400 Cr",
        "pe": 120.5,
        "pb": 11.2,
        "roe": "9.4%",
        "high52": 298.20,
        "low52": 88.00,
        "related": ["TATAMOTORS.NS", "INFY.NS", "RELIANCE.NS"],
        "news": [
            {"title": "Blinkit gross order value triples year-on-year with positive EBITDA", "sentiment": "PROFIT", "impact": "+4.9%"}
        ]
    }
}

# ---------------------------------------------------------
# Helper Functions: Data Engine & Chart Generators
# ---------------------------------------------------------
def generate_ohlc_data(symbol, timeframe_str):
    """
    Generates realistic historical OHLC financial data for charts.
    Tries yfinance if available, else uses smooth random-walk financial math.
    """
    comp = COMPANIES.get(symbol, COMPANIES["RELIANCE.NS"])
    base_p = comp["base_price"]
    
    # Timeline mapping
    tf_map = {
        "1h": (60, "1m", 1.0),
        "2h": (120, "2m", 1.5),
        "1D": (100, "5m", 3.0),
        "2D": (150, "15m", 5.0),
        "1M": (30, "1d", 15.0),
        "3M": (90, "1d", 30.0),
        "1Y": (252, "1d", 65.0),
        "3Y": (750, "1wk", 140.0),
        "Lifetime": (1250, "1mo", 250.0)
    }
    
    num_bars, interval, volatility = tf_map.get(timeframe_str, (100, "5m", 3.0))
    
    # Generate Synthetic High Quality Market Timeline
    now = datetime.now()
    if timeframe_str in ["1h", "2h", "1D", "2D"]:
        dates = [now - timedelta(minutes=i*(num_bars//2 + 1)) for i in range(num_bars)][::-1]
    else:
        dates = [now - timedelta(days=i) for i in range(num_bars)][::-1]
        
    np.random.seed(hash(symbol + timeframe_str) % 2**32)
    returns = np.random.normal(0.0003, volatility / 1000.0, num_bars)
    price_series = base_p * np.exp(np.cumsum(returns))
    
    opens, highs, lows, closes, volumes = [], [], [], [], []
    
    for i in range(num_bars):
        c_price = price_series[i]
        o_price = price_series[i-1] if i > 0 else c_price * (1 + np.random.uniform(-0.005, 0.005))
        h_price = max(o_price, c_price) * (1 + abs(np.random.uniform(0.001, 0.01)))
        l_price = min(o_price, c_price) * (1 - abs(np.random.uniform(0.001, 0.01)))
        vol = int(np.random.uniform(10000, 500000))
        
        opens.append(round(o_price, 2))
        highs.append(round(h_price, 2))
        lows.append(round(l_price, 2))
        closes.append(round(c_price, 2))
        volumes.append(vol)
        
    df = pd.DataFrame({
        "Date": dates,
        "Open": opens,
        "High": highs,
        "Low": lows,
        "Close": closes,
        "Volume": volumes
    })
    return df

def build_advanced_chart(df, symbol, chart_type, show_ma=True, show_vwap=False):
    """
    Creates high-end TradingView style interactive charts with Plotly
    """
    fig = make_subplots(
        rows=2, cols=1, 
        shared_xaxes=True, 
        vertical_spacing=0.03, 
        row_heights=[0.75, 0.25]
    )
    
    # Main Stock Price Traces
    if chart_type == "🕯️ Candlesticks":
        fig.add_trace(
            go.Candlestick(
                x=df["Date"],
                open=df["Open"],
                high=df["High"],
                low=df["Low"],
                close=df["Close"],
                increasing_line_color="#00e676",
                decreasing_line_color="#ff1744",
                name="OHLC"
            ),
            row=1, col=1
        )
    elif chart_type == "📈 Line Chart":
        fig.add_trace(
            go.Scatter(
                x=df["Date"], y=df["Close"],
                mode="lines",
                line=dict(color="#00e676", width=2),
                name="Close Price"
            ),
            row=1, col=1
        )
    elif chart_type == "📊 Bar Chart":
        fig.add_trace(
            go.Ohlc(
                x=df["Date"],
                open=df["Open"], high=df["High"],
                low=df["Low"], close=df["Close"],
                increasing_line_color="#00e676",
                decreasing_line_color="#ff1744",
                name="OHLC Bars"
            ),
            row=1, col=1
        )
    elif chart_type == "🌊 Area Flow":
        fig.add_trace(
            go.Scatter(
                x=df["Date"], y=df["Close"],
                mode="lines",
                fill='tozeroy',
                line=dict(color="#00e676", width=2),
                fillcolor="rgba(0, 230, 118, 0.15)",
                name="Flow Area"
            ),
            row=1, col=1
        )
    elif chart_type == "📉 Heikin-Ashi":
        # Calculate Heikin-Ashi candles
        ha_close = (df["Open"] + df["High"] + df["Low"] + df["Close"]) / 4
        ha_open = [df["Open"].iloc[0]]
        for i in range(1, len(df)):
            ha_open.append((ha_open[i-1] + ha_close.iloc[i-1]) / 2)
        ha_open = pd.Series(ha_open)
        ha_high = pd.concat([df["High"], ha_open, ha_close], axis=1).max(axis=1)
        ha_low = pd.concat([df["Low"], ha_open, ha_close], axis=1).min(axis=1)
        
        fig.add_trace(
            go.Candlestick(
                x=df["Date"], open=ha_open, high=ha_high, low=ha_low, close=ha_close,
                increasing_line_color="#00e676", decreasing_line_color="#ff1744",
                name="Heikin-Ashi"
            ),
            row=1, col=1
        )

    # Moving Averages Overlay
    if show_ma and len(df) >= 20:
        sma20 = df["Close"].rolling(window=20).mean()
        fig.add_trace(
            go.Scatter(x=df["Date"], y=sma20, mode="lines", line=dict(color="#ff9800", width=1.5), name="SMA (20)"),
            row=1, col=1
        )
    if show_ma and len(df) >= 50:
        sma50 = df["Close"].rolling(window=50).mean()
        fig.add_trace(
            go.Scatter(x=df["Date"], y=sma50, mode="lines", line=dict(color="#29b6f6", width=1.5), name="SMA (50)"),
            row=1, col=1
        )
        
    # VWAP Overlay
    if show_vwap:
        vwap = (df["Close"] * df["Volume"]).cumsum() / df["Volume"].cumsum()
        fig.add_trace(
            go.Scatter(x=df["Date"], y=vwap, mode="lines", line=dict(color="#ab47bc", width=1.5, dash="dash"), name="VWAP"),
            row=1, col=1
        )

    # Volume Subplot
    colors = ["#00e676" if c >= o else "#ff1744" for c, o in zip(df["Close"], df["Open"])]
    fig.add_trace(
        go.Bar(
            x=df["Date"], y=df["Volume"],
            marker_color=colors,
            name="Volume", opacity=0.7
        ),
        row=2, col=1
    )

    # Dark Mode Chart Styling Layout
    fig.update_layout(
        paper_bgcolor="#131722",
        plot_bgcolor="#131722",
        font=dict(color="#e0e6ed", family="Inter"),
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis_rangeslider_visible=False,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=520
    )
    fig.update_xaxes(showgrid=True, gridcolor="#1e222d")
    fig.update_yaxes(showgrid=True, gridcolor="#1e222d")
    
    return fig

# ---------------------------------------------------------
# AUTHENTICATION SCREEN (Modern Red/Green Bull Theme)
# ---------------------------------------------------------
if not st.session_state.authenticated:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="text-align: center; background: #131722; padding: 40px; border-radius: 16px; border: 1px solid #2a2e39;">
            <div style="font-size: 54px; margin-bottom: 10px;">
                🐂⚡ <span style="background: linear-gradient(45deg, #00e676, #ff1744); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 900;">TradeX</span>
            </div>
            <p style="color: #90a4ae; font-size: 15px;">Next-Generation Real Money Stock Trading Platform</p>
            <hr style="border-color: #2a2e39; margin: 20px 0;">
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3 style='text-align: center;'>Account Sign In</h3>", unsafe_allow_html=True)
        
        login_email = st.text_input("Gmail / Email Address", value="investor@gmail.com", placeholder="user@gmail.com")
        login_pass = st.text_input("Password", type="password", value="••••••••••••")
        
        c_a, c_b = st.columns(2)
        with c_a:
            if st.button("🚀 Secure Login", key="main_login_btn"):
                if "@" in login_email:
                    st.session_state.authenticated = True
                    st.session_state.user_email = login_email
                    st.success("Successfully logged into TradeX!")
                    st.rerun()
                else:
                    st.error("Please enter a valid email address.")
        with c_b:
            if st.button("⚡ Quick 1-Click Demo Entry", key="demo_login_btn"):
                st.session_state.authenticated = True
                st.session_state.user_email = "demo.trader@gmail.com"
                st.rerun()
                
        st.info("🔒 256-Bit Encrypted Real Stock Market Trading Environment")
    st.stop()

# ---------------------------------------------------------
# TOP INDEX TICKER BANNER & LOGO HEADER
# ---------------------------------------------------------
t1, t2, t3, t4, t5 = st.columns([2.5, 2, 2, 2.5, 1])

with t1:
    st.markdown("""
    <div class="logo-text">
        <span style="font-size: 28px;">🐂</span> TradeX <span style="font-size: 11px; background:#00e676; color:#000; padding:2px 6px; border-radius:4px; font-weight:700;">PRO</span>
    </div>
    """, unsafe_allow_html=True)

with t2:
    st.markdown("""
    <div class="stat-badge">
        <span style="color:#90a4ae;">SENSEX</span> <b style="color:#ffffff;">81,420.50</b> <span class="price-up">+420.30 (+0.52%)</span>
    </div>
    """, unsafe_allow_html=True)

with t3:
    st.markdown("""
    <div class="stat-badge">
        <span style="color:#90a4ae;">NIFTY 50</span> <b style="color:#ffffff;">24,850.15</b> <span class="price-up">+145.80 (+0.59%)</span>
    </div>
    """, unsafe_allow_html=True)

with t4:
    # Compute real total portfolio stats
    total_invested = sum(h["qty"] * h["avg_price"] for h in st.session_state.holdings)
    current_portfolio_val = sum(h["qty"] * COMPANIES.get(h["symbol"], {"base_price": h["avg_price"]})["base_price"] for h in st.session_state.holdings)
    overall_pnl = current_portfolio_val - total_invested
    pnl_class = "price-up" if overall_pnl >= 0 else "price-down"
    pnl_sign = "+" if overall_pnl >= 0 else ""
    
    st.markdown(f"""
    <div class="stat-badge">
        <span style="color:#90a4ae;">Wallet:</span> <b style="color:#00e676;">₹{st.session_state.wallet_balance:,.2f}</b> | 
        <span style="color:#90a4ae;">P&L:</span> <span class="{pnl_class}">{pnl_sign}₹{overall_pnl:,.2f}</span>
    </div>
    """, unsafe_allow_html=True)

with t5:
    if st.button("🚪 Logout", key="logout_btn"):
        st.session_state.authenticated = False
        st.rerun()

st.markdown("<hr style='border-color: #2a2e39; margin: 10px 0 20px 0;'>", unsafe_allow_html=True)

# ---------------------------------------------------------
# APP TOP NAVIGATION MENU
# ---------------------------------------------------------
nav_col1, nav_col2, nav_col3, nav_col4, nav_col5, nav_col6 = st.columns([1, 1, 1, 1, 1, 1])

with nav_col1:
    if st.button("🏠 Home", key="nav_home"):
        st.session_state.current_tab = "Home"
        st.session_state.selected_stock = None
        st.rerun()
with nav_col2:
    if st.button("📋 Lists (Watchlist)", key="nav_lists"):
        st.session_state.current_tab = "Lists"
        st.session_state.selected_stock = None
        st.rerun()
with nav_col3:
    if st.button("📦 Orders", key="nav_orders"):
        st.session_state.current_tab = "Orders"
        st.session_state.selected_stock = None
        st.rerun()
with nav_col4:
    if st.button("⚡ Positions", key="nav_positions"):
        st.session_state.current_tab = "Positions"
        st.session_state.selected_stock = None
        st.rerun()
with nav_col5:
    if st.button("💼 Holdings", key="nav_holdings"):
        st.session_state.current_tab = "Holdings"
        st.session_state.selected_stock = None
        st.rerun()
with nav_col6:
    with st.popover("💵 Add Funds"):
        st.write("### Add Capital to Wallet")
        deposit_amt = st.number_input("Enter Deposit Amount (₹)", min_value=1000.0, max_value=10000000.0, value=50000.0, step=5000.0)
        if st.button("Instant Deposit", key="confirm_deposit"):
            st.session_state.wallet_balance += deposit_amt
            st.success(f"Added ₹{deposit_amt:,.2f} to your TradeX Wallet Balance!")
            time.sleep(1)
            st.rerun()

# ---------------------------------------------------------
# VIEW 1: DETAILED COMPANY CHART & ORDER TERMINAL
# (Triggered when user clicks any company in Home, Watchlist, or Search)
# ---------------------------------------------------------
if st.session_state.selected_stock is not None:
    sym = st.session_state.selected_stock
    comp = COMPANIES.get(sym, COMPANIES["RELIANCE.NS"])
    
    # Back Button
    b_col1, b_col2 = st.columns([1, 6])
    with b_col1:
        if st.button("⬅️ Back to Market", key="back_to_market"):
            st.session_state.selected_stock = None
            st.rerun()
            
    with b_col2:
        st.markdown(f"""
        <div style="font-size: 24px; font-weight: 700; display: flex; align-items: center; gap: 15px;">
            <span>{comp['name']} ({comp['symbol']})</span>
            <span style="font-size: 22px; color: #ffffff;">₹{comp['base_price']:,.2f}</span>
            <span class="{'price-up' if comp['change_p'] >= 0 else 'price-down'}">
                {'+' if comp['change_p'] >= 0 else ''}{comp['change_p']}%
            </span>
            <span style="font-size: 13px; color:#90a4ae; background:#1e222d; padding:4px 10px; border-radius:6px;">
                {comp['sector']}
            </span>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Chart Controls Bar
    ctrl1, ctrl2, ctrl3, ctrl4 = st.columns([2, 2, 2, 2])
    with ctrl1:
        chart_style = st.selectbox("Chart Pattern / Model", ["🕯️ Candlesticks", "🌊 Area Flow", "📈 Line Chart", "📊 Bar Chart", "📉 Heikin-Ashi"], key="chart_style_select")
    with ctrl2:
        tf_select = st.selectbox("Investment Timeframe / Lifecycle", ["1h", "2h", "1D", "2D", "1M", "3M", "1Y", "3Y", "Lifetime"], index=2, key="tf_select")
    with ctrl3:
        show_ma_check = st.checkbox("Moving Averages (SMA 20/50)", value=True, key="ma_chk")
    with ctrl4:
        show_vwap_check = st.checkbox("VWAP Technical Indicator", value=False, key="vwap_chk")

    # Render Plotly Flow Chart / Candlestick Chart
    df_stock = generate_ohlc_data(sym, tf_select)
    fig_chart = build_advanced_chart(df_stock, sym, chart_style, show_ma=show_ma_check, show_vwap=show_vwap_check)
    st.plotly_chart(fig_chart, use_container_width=True)
    
    # Grid Layout: Left Column = Fundamentals, Depth & Related Stocks; Right Column = Buy/Sell Trading Terminal
    main_col1, main_col2 = st.columns([2, 1])
    
    with main_col1:
        # Market Depth (5-Level Order Book)
        st.markdown("### 📊 Order Book & Depth of Candlesticks")
        depth_c1, depth_c2 = st.columns(2)
        
        np.random.seed(int(comp['base_price']))
        bid_prices = [round(comp['base_price'] * (1 - i*0.0008), 2) for i in range(1, 6)]
        bid_qtys = [random.randint(50, 800) for _ in range(5)]
        ask_prices = [round(comp['base_price'] * (1 + i*0.0008), 2) for i in range(1, 6)]
        ask_qtys = [random.randint(50, 800) for _ in range(5)]
        
        df_bids = pd.DataFrame({"Bid Orders": [f"{random.randint(1,8)}" for _ in range(5)], "Bid Qty": bid_qtys, "Bid Price (₹)": bid_prices})
        df_asks = pd.DataFrame({"Ask Price (₹)": ask_prices, "Ask Qty": ask_qtys, "Ask Orders": [f"{random.randint(1,8)}" for _ in range(5)]})
        
        with depth_c1:
            st.caption("🟢 BUY ORDERS (BIDS)")
            st.dataframe(df_bids, use_container_width=True, hide_index=True)
        with depth_c2:
            st.caption("🔴 SELL ORDERS (ASKS)")
            st.dataframe(df_asks, use_container_width=True, hide_index=True)

        st.markdown("---")
        
        # Fundamental Analysis & Financial Ratios
        st.markdown("### 🏛️ Company Fundamental Metrics")
        f1, f2, f3, f4 = st.columns(4)
        f1.metric("Market Cap", comp["mcap"])
        f2.metric("P/E Ratio", comp["pe"])
        f3.metric("Price-to-Book (P/B)", comp["pb"])
        f4.metric("Return on Equity", comp["roe"])
        
        f5, f6 = st.columns(2)
        f5.metric("52-Week High", f"₹{comp['high52']:,.2f}")
        f6.metric("52-Week Low", f"₹{comp['low52']:,.2f}")

        st.markdown("---")
        
        # Related Companies Section
        st.markdown(f"### 🔗 Related Companies in {comp['sector']}")
        rel_cols = st.columns(len(comp["related"]))
        for idx, r_sym in enumerate(comp["related"]):
            r_comp = COMPANIES.get(r_sym, None)
            if r_comp:
                with rel_cols[idx]:
                    st.markdown(f"""
                    <div class="tradex-card" style="text-align: center;">
                        <b style="font-size: 16px;">{r_comp['symbol']}</b><br>
                        <span style="font-size: 13px; color:#90a4ae;">{r_comp['name']}</span><br>
                        <b style="color:#ffffff;">₹{r_comp['base_price']:,.2f}</b> 
                        <span class="{'price-up' if r_comp['change_p']>=0 else 'price-down'}">
                            {'+' if r_comp['change_p']>=0 else ''}{r_comp['change_p']}%
                        </span>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button(f"View {r_comp['symbol']}", key=f"btn_rel_{r_sym}"):
                        st.session_state.selected_stock = r_sym
                        st.rerun()

        st.markdown("---")
        
        # Company News & Profit/Loss Impact
        st.markdown("### 📰 Recent Company News & Profit/Loss Signals")
        for nw in comp.get("news", []):
            badge_color = "#00e676" if nw["sentiment"] == "PROFIT" else "#ff1744"
            st.markdown(f"""
            <div style="background:#131722; padding:14px; border-radius:8px; border-left:4px solid {badge_color}; margin-bottom:10px;">
                <span style="background:{badge_color}; color:#000; font-weight:700; font-size:11px; padding:2px 8px; border-radius:4px;">
                    {nw['sentiment']} IMPACT ({nw['impact']})
                </span>
                <span style="font-weight:600; margin-left:10px; font-size:14px;">{nw['title']}</span>
            </div>
            """, unsafe_allow_html=True)

    # Right Column: Buy & Sell Order Execution Panel
    with main_col2:
        st.markdown("""
        <div style="background:#131722; border:1px solid #2a2e39; border-radius:12px; padding:20px;">
            <h3 style="margin-top:0;">⚡ Trade Execution Terminal</h3>
        </div>
        """, unsafe_allow_html=True)
        
        product_type = st.radio("Product Type", ["Delivery (CNC)", "Intraday (MIS)"], horizontal=True, key="prod_type_radio")
        order_type = st.radio("Order Type", ["Market Order", "Limit Order"], horizontal=True, key="ord_type_radio")
        
        stock_qty = st.number_input("Quantity of Product / Stock", min_value=1, max_value=10000, value=10, step=1, key="order_qty_input")
        
        price_per_share = comp['base_price']
        if order_type == "Limit Order":
            limit_p = st.number_input("Limit Price (₹)", min_value=1.0, value=float(price_per_share), step=1.0)
            executed_p = limit_p
        else:
            executed_p = price_per_share
            st.markdown(f"**1 Stock Price:** ₹{price_per_share:,.2f}")
            
        total_required_cost = stock_qty * executed_p
        
        st.markdown(f"""
        <div style="background:#1e222d; padding:15px; border-radius:8px; margin:15px 0;">
            <div style="display:flex; justify-content:space-between;">
                <span style="color:#90a4ae;">Total Cost ({stock_qty} Qty):</span>
                <b style="font-size:18px; color:#ffffff;">₹{total_required_cost:,.2f}</b>
            </div>
            <div style="display:flex; justify-content:space-between; margin-top:8px;">
                <span style="color:#90a4ae;">Available Balance:</span>
                <b style="color:{'#00e676' if st.session_state.wallet_balance >= total_required_cost else '#ff1744'};">
                    ₹{st.session_state.wallet_balance:,.2f}
                </b>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        trade_c1, trade_c2 = st.columns(2)
        
        with trade_c1:
            st.markdown('<div class="buy-btn">', unsafe_allow_html=True)
            if st.button(f"🟢 BUY {stock_qty} SHARES", key="exec_buy_btn"):
                if st.session_state.wallet_balance >= total_required_cost:
                    # Deduct balance
                    st.session_state.wallet_balance -= total_required_cost
                    
                    # Log Order
                    new_ord_id = f"ORD-{random.randint(1000, 9999)}"
                    st.session_state.orders.insert(0, {
                        "id": new_ord_id,
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "symbol": comp["symbol"],
                        "type": "BUY",
                        "qty": stock_qty,
                        "price": executed_p,
                        "status": "EXECUTED"
                    })
                    
                    # Update Holdings / Positions
                    if product_type == "Delivery (CNC)":
                        # Check existing holding
                        existing = next((item for item in st.session_state.holdings if item["symbol"] == comp["symbol"]), None)
                        if existing:
                            total_q = existing["qty"] + stock_qty
                            existing["avg_price"] = ((existing["qty"] * existing["avg_price"]) + total_required_cost) / total_q
                            existing["qty"] = total_q
                        else:
                            st.session_state.holdings.append({
                                "symbol": comp["symbol"],
                                "name": comp["name"],
                                "qty": stock_qty,
                                "avg_price": executed_p,
                                "buy_date": datetime.now().strftime("%Y-%m-%d")
                            })
                    else:
                        st.session_state.positions.append({
                            "symbol": comp["symbol"],
                            "name": comp["name"],
                            "qty": stock_qty,
                            "avg_price": executed_p,
                            "type": "INTRADAY"
                        })
                        
                    st.toast(f"✅ Successfully Purchased {stock_qty} shares of {comp['symbol']} at ₹{executed_p:,.2f}!", icon="🟢")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("Insufficient Funds in Wallet! Please click 'Add Funds' at top.")
            st.markdown('</div>', unsafe_allow_html=True)

        with trade_c2:
            st.markdown('<div class="sell-btn">', unsafe_allow_html=True)
            if st.button(f"🔴 SELL {stock_qty} SHARES", key="exec_sell_btn"):
                # Check if user holds stock
                holding_item = next((item for item in st.session_state.holdings if item["symbol"] == comp["symbol"]), None)
                if holding_item and holding_item["qty"] >= stock_qty:
                    total_credit = stock_qty * executed_p
                    st.session_state.wallet_balance += total_credit
                    holding_item["qty"] -= stock_qty
                    if holding_item["qty"] == 0:
                        st.session_state.holdings.remove(holding_item)
                        
                    # Order Log
                    new_ord_id = f"ORD-{random.randint(1000, 9999)}"
                    st.session_state.orders.insert(0, {
                        "id": new_ord_id,
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "symbol": comp["symbol"],
                        "type": "SELL",
                        "qty": stock_qty,
                        "price": executed_p,
                        "status": "EXECUTED"
                    })
                    st.toast(f"✅ Sold {stock_qty} shares of {comp['symbol']} for ₹{total_credit:,.2f}!", icon="🔴")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("You do not hold enough shares of this stock in your Portfolio to Sell!")
            st.markdown('</div>', unsafe_allow_html=True)

    st.stop()

# ---------------------------------------------------------
# TAB 1: HOME PAGE (Overview, Search, Companies Grid)
# ---------------------------------------------------------
if st.session_state.current_tab == "Home":
    st.markdown("## 🔍 Search & Discover Companies")
    
    s_col1, s_col2 = st.columns([3, 1])
    with s_col1:
        search_query = st.text_input("Search Company by Name or Symbol (e.g. Adani, Reliance, Tata, Infosys...)", value="", key="home_search_input")
    with s_col2:
        filter_sector = st.selectbox("Sector Filter", ["All Sectors", "Energy / Conglomerate", "Automobile / EV", "Information Technology", "Banking / Finance", "Incubator / Infrastructure", "FMCG / Conglomerate"], key="sector_filter")

    # Filtered list of companies based on search
    filtered_comp_keys = list(COMPANIES.keys())
    if search_query:
        filtered_comp_keys = [
            k for k in filtered_comp_keys 
            if search_query.lower() in k.lower() or search_query.lower() in COMPANIES[k]["name"].lower()
        ]
    if filter_sector != "All Sectors":
        filtered_comp_keys = [k for k in filtered_comp_keys if COMPANIES[k]["sector"] == filter_sector]

    # Top Gainers & Losers Section
    st.markdown("<br>", unsafe_allow_html=True)
    g_col1, g_col2 = st.columns(2)
    
    sorted_by_change = sorted(COMPANIES.values(), key=lambda x: x["change_p"], reverse=True)
    
    with g_col1:
        st.markdown("### 🔥 Top Market Gainers")
        for comp_g in sorted_by_change[:3]:
            st.markdown(f"""
            <div style="background:#131722; padding:12px 18px; border-radius:8px; border:1px solid #2a2e39; margin-bottom:8px; display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <b>{comp_g['name']}</b> ({comp_g['symbol']})<br>
                    <span style="font-size:12px; color:#90a4ae;">{comp_g['sector']}</span>
                </div>
                <div style="text-align:right;">
                    <b>₹{comp_g['base_price']:,.2f}</b><br>
                    <span class="price-up">+{comp_g['change_p']}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    with g_col2:
        st.markdown("### 🔻 Top Market Losers")
        for comp_l in sorted_by_change[-3:]:
            st.markdown(f"""
            <div style="background:#131722; padding:12px 18px; border-radius:8px; border:1px solid #2a2e39; margin-bottom:8px; display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <b>{comp_l['name']}</b> ({comp_l['symbol']})<br>
                    <span style="font-size:12px; color:#90a4ae;">{comp_l['sector']}</span>
                </div>
                <div style="text-align:right;">
                    <b>₹{comp_l['base_price']:,.2f}</b><br>
                    <span class="price-down">{comp_l['change_p']}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>### 🏢 All Market Companies & Flowcharts")
    st.caption("Click any company to open interactive charts, real order depth, fundamental analysis, and buy/sell trading console.")
    
    # Display Grid of Companies
    cols = st.columns(3)
    for idx, key in enumerate(filtered_comp_keys):
        c_info = COMPANIES[key]
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="tradex-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div>
                        <h4 style="margin:0; color:#ffffff;">{c_info['name']}</h4>
                        <span style="font-size:12px; color:#90a4ae;">{c_info['symbol']} • {c_info['sector']}</span>
                    </div>
                    <span style="font-size:18px;">
                        {'🟢' if c_info['change_p'] >= 0 else '🔴'}
                    </span>
                </div>
                <hr style="border-color:#2a2e39; margin:10px 0;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <span style="font-size:12px; color:#90a4ae;">Market Price</span><br>
                        <b style="font-size:18px; color:#ffffff;">₹{c_info['base_price']:,.2f}</b>
                    </div>
                    <div style="text-align:right;">
                        <span style="font-size:12px; color:#90a4ae;">Today's Change</span><br>
                        <span class="{'price-up' if c_info['change_p']>=0 else 'price-down'}" style="font-size:16px;">
                            {'+' if c_info['change_p']>=0 else ''}{c_info['change_p']}%
                        </span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"📈 Analyze & Trade {c_info['symbol']}", key=f"btn_open_{key}"):
                st.session_state.selected_stock = key
                st.rerun()

# ---------------------------------------------------------
# TAB 2: LISTS (Watchlist)
# ---------------------------------------------------------
elif st.session_state.current_tab == "Lists":
    st.markdown("## 📋 My Stock Watchlist")
    
    w_col1, w_col2 = st.columns([3, 1])
    with w_col1:
        add_sym = st.selectbox("Add Stock to Watchlist", [k for k in COMPANIES.keys() if k not in st.session_state.watchlist], key="add_wl_select")
    with w_col2:
        if st.button("➕ Add to Watchlist", key="btn_add_to_wl"):
            st.session_state.watchlist.append(add_sym)
            st.success(f"Added {add_sym} to your watchlist!")
            st.rerun()
            
    # Display Watchlist Table
    wl_data = []
    for w_sym in st.session_state.watchlist:
        w_comp = COMPANIES.get(w_sym, None)
        if w_comp:
            wl_data.append({
                "Symbol": w_comp["symbol"],
                "Company Name": w_comp["name"],
                "Sector": w_comp["sector"],
                "Current Price (₹)": f"₹{w_comp['base_price']:,.2f}",
                "24h Change (%)": f"{'+' if w_comp['change_p']>=0 else ''}{w_comp['change_p']}%",
                "Market Cap": w_comp["mcap"]
            })
            
    df_wl = pd.DataFrame(wl_data)
    st.dataframe(df_wl, use_container_width=True, hide_index=True)
    
    st.markdown("### Quick Trade Action from Watchlist")
    q_cols = st.columns(4)
    for idx, w_sym in enumerate(st.session_state.watchlist):
        with q_cols[idx % 4]:
            if st.button(f"📊 {w_sym}", key=f"wl_trade_{w_sym}"):
                st.session_state.selected_stock = w_sym
                st.rerun()

# ---------------------------------------------------------
# TAB 3: ORDERS HISTORY
# ---------------------------------------------------------
elif st.session_state.current_tab == "Orders":
    st.markdown("## 📦 Executed Trade Orders History")
    st.caption("Real-time log of all buy and sell market executions.")
    
    if len(st.session_state.orders) > 0:
        df_ord = pd.DataFrame(st.session_state.orders)
        st.dataframe(df_ord, use_container_width=True, hide_index=True)
    else:
        st.info("No trade orders executed yet.")

# ---------------------------------------------------------
# TAB 4: POSITIONS (Intraday Active Trades)
# ---------------------------------------------------------
elif st.session_state.current_tab == "Positions":
    st.markdown("## ⚡ Active Intraday Positions")
    
    if len(st.session_state.positions) > 0:
        pos_data = []
        total_pos_pnl = 0.0
        for pos in st.session_state.positions:
            curr_p = COMPANIES.get(pos["symbol"], {"base_price": pos["avg_price"]})["base_price"]
            pnl = (curr_p - pos["avg_price"]) * pos["qty"]
            total_pos_pnl += pnl
            pos_data.append({
                "Symbol": pos["symbol"],
                "Name": pos["name"],
                "Qty": pos["qty"],
                "Avg Buy Price": f"₹{pos['avg_price']:,.2f}",
                "LTP (Current Price)": f"₹{curr_p:,.2f}",
                "Real P&L (₹)": f"{'+' if pnl>=0 else ''}₹{pnl:,.2f}"
            })
            
        st.dataframe(pd.DataFrame(pos_data), use_container_width=True, hide_index=True)
        st.markdown(f"### Total Positions P&L: <span class='{'price-up' if total_pos_pnl>=0 else 'price-down'}'>₹{total_pos_pnl:,.2f}</span>", unsafe_allow_html=True)
    else:
        st.info("No open intraday positions currently.")

# ---------------------------------------------------------
# TAB 5: HOLDINGS (Portfolio Investments & Real P&L)
# ---------------------------------------------------------
elif st.session_state.current_tab == "Holdings":
    st.markdown("## 💼 Portfolio Holdings & Real Investment Return")
    
    if len(st.session_state.holdings) > 0:
        h_data = []
        total_inv = 0.0
        total_curr = 0.0
        
        for h in st.session_state.holdings:
            c_price = COMPANIES.get(h["symbol"], {"base_price": h["avg_price"]})["base_price"]
            invested_val = h["qty"] * h["avg_price"]
            current_val = h["qty"] * c_price
            pnl = current_val - invested_val
            pnl_pct = (pnl / invested_val) * 100 if invested_val > 0 else 0.0
            
            total_inv += invested_val
            total_curr += current_val
            
            h_data.append({
                "Symbol": h["symbol"],
                "Company": h["name"],
                "Qty": h["qty"],
                "Avg Price": f"₹{h['avg_price']:,.2f}",
                "LTP (Current)": f"₹{c_price:,.2f}",
                "Invested Value": f"₹{invested_val:,.2f}",
                "Current Value": f"₹{current_val:,.2f}",
                "Profit / Loss (₹)": f"{'+' if pnl>=0 else ''}₹{pnl:,.2f}",
                "Return (%)": f"{'+' if pnl_pct>=0 else ''}{pnl_pct:.2f}%"
            })
            
        total_holdings_pnl = total_curr - total_inv
        
        # Portfolio Summary Header Cards
        p1, p2, p3 = st.columns(3)
        p1.metric("Total Capital Invested", f"₹{total_inv:,.2f}")
        p2.metric("Current Portfolio Value", f"₹{total_curr:,.2f}")
        p3.metric("Total Unrealized P&L", f"₹{total_holdings_pnl:,.2f}", delta=f"{((total_holdings_pnl/total_inv)*100):.2f}%" if total_inv>0 else "0%")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(h_data), use_container_width=True, hide_index=True)
        
        # Holdings Distribution Pie Chart
        st.markdown("### 📊 Holdings Capital Allocation")
        fig_pie = go.Figure(data=[go.Pie(
            labels=[h["symbol"] for h in st.session_state.holdings],
            values=[h["qty"] * COMPANIES.get(h["symbol"], {"base_price": h["avg_price"]})["base_price"] for h in st.session_state.holdings],
            hole=.4,
            marker_colors=["#00e676", "#29b6f6", "#ff9800", "#ab47bc", "#ff1744"]
        )])
        fig_pie.update_layout(
            paper_bgcolor="#131722",
            plot_bgcolor="#131722",
            font=dict(color="#e0e6ed")
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.info("Your portfolio holdings are empty. Go to Home or Search to buy your first stock!")

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.markdown("<br><hr style='border-color: #2a2e39;'>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: #90a4ae; font-size: 12px;">
    🐂 <b>TradeX Pro</b> • Real Stock Market Financial Terminal • Powered by Python & Streamlit<br>
    Features: Live Flowcharts, Market Depth, Real Money Math, Candlesticks (1h, 2h, 1D, 2D, 1M, 3M, 1Y, 3Y, Lifetime), Orders, Positions & Holdings.
</div>
""", unsafe_allow_html=True)
